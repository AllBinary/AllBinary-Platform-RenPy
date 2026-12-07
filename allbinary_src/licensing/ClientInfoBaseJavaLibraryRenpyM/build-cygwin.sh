#!/usr/bin/env bash

# Checks the generated Ren'Py script (.rpy, one Java class each: its Python module in an init python block, see
# converter/renpy/RenpyPythonModuleWrapper) with the Ren'Py SDK and copies it to the output folder (META-INF/renpy of the jar).
#
# The check is a Ren'Py game in a temporary folder whose game/ holds the runtime (J2SEForRenpyLibraryRenpyM: allbinary_renpy.py
# and the java.* Python modules), the .rpy files of every Ren'Py dependency (direct and transitive, optional ones too, from
# the jars in the local Maven repository, like the Python build's import check reads them from the dependency projects) and
# this project's .rpy files, plus jcheck.rpy whose init block imports (defines) every module of this project
# (allbinary_renpy.jr_check). `renpy.py <game> lint` then:
# - parses every .rpy file and compiles every Python block (a Python syntax error in any file fails),
# - runs the init blocks, so each project module's code and class bodies run with their module level imports (like the
#   Python build's import check); a failing module raises and fails lint,
# - runs the Ren'Py lint checks.
# A lint exit status other than 0 fails the build, and so does a missing or failed jcheck report (the check must run).
# Arguments (PlannedLanguagePomBuildUpdater): sourceDir outputDir objectDir dependencyDir runtimeDir renpySdk flags artifactId failOnError

set -uo pipefail

export PATH="/usr/local/bin:/usr/bin:/bin:$PATH"

source_dir="$(cygpath -u "$1")"
output_dir="$(cygpath -u "$2")"
dependency_dir=""
if [ -n "${4:-}" ]; then
    dependency_dir="$(cygpath -u "$4")"
fi
runtime_dir="$(cygpath -u "${5:-G:/mnt/bc/mydev/workrenpy/j2me/J2SEForRenpyLibraryRenpyM/src/main/java}")"
sdk="$(cygpath -u "${6:-C:/renpy/renpy-8.6.2-sdk}")"
artifact_id="${8:-}"
fail_on_error="${9:-true}"
project_dir="$(cd "$(dirname "$0")" && pwd)"
# One module check may load a few thousand files; RENPY_CHECK_TIMEOUT (seconds) bounds it
check_timeout="${RENPY_CHECK_TIMEOUT:-3600}"

rm -rf "$output_dir"
mkdir -p "$output_dir"

if [ ! -d "$source_dir" ]; then
    echo "No Ren'Py sources: $source_dir"
    exit 0
fi
mapfile -d '' sources < <(cd "$source_dir" && find . -type f -name '*.rpy' -print0 | sort -z)
if [ "${#sources[@]}" -eq 0 ]; then
    echo "No Ren'Py sources: $source_dir"
    exit 0
fi
if [ ! -f "$runtime_dir/allbinary_renpy.py" ]; then
    echo "Ren'Py runtime not found: $runtime_dir/allbinary_renpy.py" >&2
    exit 1
fi
python="$sdk/lib/py3-windows-x86_64/python.exe"
if [ ! -x "$python" ] || [ ! -f "$sdk/renpy.py" ]; then
    echo "Ren'Py SDK not found: $sdk" >&2
    exit 1
fi

# A short folder: Ren'Py writes .rpyc files next to the .rpy files and the Java package paths are long (Windows 260 limit)
check_dir="$(mktemp -d /tmp/rp.XXXXXX)"
trap 'rm -rf "$check_dir"' EXIT
game="$check_dir/game"
mkdir -p "$game"
cp -R "$runtime_dir/." "$game/"
find "$game" -name '__pycache__' -prune -exec rm -rf {} +

# The local Maven repository
repository="$(sed -n 's:.*<localRepository>\([^<]*\)</localRepository>.*:\1:p' "$(cygpath -u "${USERPROFILE:-$HOME}")/.m2/settings.xml" 2>/dev/null | head -1)"
[ -n "$repository" ] || repository="$(cygpath -m "${USERPROFILE:-$HOME}")/.m2/repository"
repository="$(cygpath -u "$repository")"

# groupId artifactId version of each Ren'Py dependency of a pom (not in comments, not test scope).
# Tier 3: a groupId ${project.groupId} (most AllBinary poms) is the pom's own groupId (or its parent's); before, the folder
# ${project/groupId} was looked up (and ${project.version} as 1.0.0-SNAPSHOT), so those dependencies were reported "not in the
# local repository" and only the ones Maven unpacked (direct and non-optional transitive) were in the check.
pom_dependencies() {
    perl -0777 -ne '
        s/<!--.*?-->//gs;
        s/<build>.*?<\/build>//gs;
        s/<dependencyManagement>.*?<\/dependencyManagement>//gs;
        my $own = $_;
        $own =~ s/<dependencies>.*?<\/dependencies>//gs;
        my ($parent_group) = $own =~ /<parent>.*?<groupId>\s*([^<]*?)\s*<\/groupId>.*?<\/parent>/s;
        $own =~ s/<parent>.*?<\/parent>//gs;
        my ($project_group) = $own =~ /<groupId>\s*([^<]*?)\s*<\/groupId>/;
        $project_group = $parent_group unless defined $project_group && $project_group ne "";
        $project_group = "org.allbinary" unless defined $project_group && $project_group ne "" && $project_group !~ /\$/;
        my ($project_version) = $own =~ /<version>\s*([^<]*?)\s*<\/version>/;
        while (/<dependency>(.*?)<\/dependency>/gs) {
            my $d = $1;
            my ($g) = $d =~ /<groupId>\s*([^<]*?)\s*<\/groupId>/;
            my ($a) = $d =~ /<artifactId>\s*([^<]*?)\s*<\/artifactId>/;
            my ($v) = $d =~ /<version>\s*([^<]*?)\s*<\/version>/;
            my ($s) = $d =~ /<scope>\s*([^<]*?)\s*<\/scope>/;
            next if defined $s && $s eq "test";
            next unless defined $a && $a =~ /Renpy$/;
            $g = $project_group if defined $g && $g =~ /^\$\{(project|pom)\.groupId\}$/;
            $g = "org.allbinary" unless defined $g && $g ne "" && $g !~ /\$/;
            $v = $project_version if defined $v && $v =~ /^\$\{(project|pom)\.version\}$/ && defined $project_version;
            $v = "1.0.0-SNAPSHOT" unless defined $v && $v ne "" && $v !~ /\$/;
            print "$g $a $v\n";
        }' "$1"
}

# The dependencies, breadth first from this project's pom, each from its jar (META-INF/renpy) and pom in the repository
declare -A visited=()
queue=("$project_dir/pom.xml")
dependency_jars=0
missing_dependencies=()
while [ "${#queue[@]}" -gt 0 ]; do
    pom="${queue[0]}"
    queue=("${queue[@]:1}")
    while read -r group artifact version; do
        [ -n "$artifact" ] || continue
        [ "$artifact" = "$artifact_id" ] && continue
        [ -n "${visited[$artifact]+set}" ] && continue
        visited[$artifact]=1
        folder="$repository/${group//.//}/$artifact/$version"
        jar="$folder/$artifact-$version.jar"
        dependency_pom="$folder/$artifact-$version.pom"
        if [ ! -f "$dependency_pom" ]; then
            missing_dependencies+=("$artifact")
            continue
        fi
        queue+=("$dependency_pom")
        if [ -f "$jar" ]; then
            unzip -q -o "$jar" 'META-INF/renpy/*' -d "$check_dir/dependencies" >/dev/null 2>&1
            dependency_jars=$((dependency_jars + 1))
        fi
    done < <(pom_dependencies "$pom")
done
if [ -d "$check_dir/dependencies/META-INF/renpy" ]; then
    cp -R "$check_dir/dependencies/META-INF/renpy/." "$game/"
fi
# The dependencies Maven unpacked (the direct ones), in case one is not installed in the repository
if [ -n "$dependency_dir" ] && [ -d "$dependency_dir" ]; then
    cp -R "$dependency_dir/." "$game/"
fi
if [ "${#missing_dependencies[@]}" -gt 0 ]; then
    echo "Ren'Py dependencies not in the local repository (not checked): ${missing_dependencies[*]}"
fi
# The project's files last, so they replace a dependency's file of the same class
cp -R "$source_dir/." "$game/"

# The modules of this project (the name each file registers)
modules=()
for source in "${sources[@]}"; do
    name="$(grep -o -m1 'jr_module("[^"]*"' "$source_dir/$source" | sed 's/jr_module("//; s/"$//')"
    if [ -n "$name" ]; then
        modules+=("$name")
    fi
done
report="$check_dir/jcheck.txt"
{
    printf 'init 1000 python:\n'
    printf '    import allbinary_renpy\n'
    printf '    allbinary_renpy.jr_check([\n'
    for name in "${modules[@]}"; do
        printf '        "%s",\n' "$name"
    done
    printf '    ], r"%s")\n' "$(cygpath -w "$report")"
} > "$game/jcheck.rpy"

files="$(find "$game" -type f -name '*.rpy' | wc -l)"
echo "Ren'Py check: ${#sources[@]} project files (${#modules[@]} modules), $files .rpy files in all, $dependency_jars dependency jars"
( cd "$check_dir" && SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy timeout "$check_timeout" "$python" "$(cygpath -w "$sdk/renpy.py")" "$(cygpath -w "$check_dir")" lint ) > "$check_dir/lint.out" 2>&1 < /dev/null
lint_status=$?

status=0
if [ "$lint_status" -ne 0 ]; then
    echo "Ren'Py lint failed (exit $lint_status)" >&2
    for log in errors.txt traceback.txt; do
        if [ -f "$check_dir/$log" ]; then
            echo "--- $log" >&2
            head -80 "$check_dir/$log" >&2
        fi
    done
    tail -40 "$check_dir/lint.out" >&2
    status=1
fi
if [ -f "$report" ]; then
    grep '^FAILED ' "$report" | head -100 >&2
    tail -1 "$report"
    if ! tail -1 "$report" | tr -d '\r' | grep -q ' failed 0$'; then
        status=1
    fi
else
    echo "Ren'Py check report is missing (the init blocks did not run): $report" >&2
    status=1
fi

if [ "$status" -ne 0 ] && [ "$fail_on_error" != "true" ]; then
    echo "Ren'Py check failed, renpy fail on error is false: continuing" >&2
    status=0
fi

for source in "${sources[@]}"; do
    relative_path="${source#./}"
    mkdir -p "$output_dir/$(dirname "$relative_path")"
    cp "$source_dir/$relative_path" "$output_dir/$relative_path"
done
copied="$(find "$output_dir" -type f -name '*.rpy' | wc -l)"
if [ "$copied" -ne "${#sources[@]}" ]; then
    echo "Ren'Py output has $copied of ${#sources[@]} files: $output_dir" >&2
    status=1
fi

exit $status
