#!/usr/bin/env bash
# Ren'Py check of the converted project, run by the exec plugin of its pom (PlannedLanguagePomBuildUpdater Renpy).
# RenpyBuildCheck (Java) puts the runtime J2SEForRenpyLibraryRenpyM, the dependency module files (the Ren'Py projects of the
# module's Maven class path, found by artifactId and version in the Ren'Py roots; a file several projects have comes from the
# copy Java would load: java-classpath-order.txt of the module) and this project in one Ren'Py game, then the Ren'Py SDK's
# lint (renpy.py <game> lint) parses and compiles every .rpy file and runs the init blocks, where jcheck.rpy runs
# allbinary_renpy.jr_check_main: every project module is imported (defined), checked (names, imports, Class/self/super
# calls) and every pending static initializer is run (a Java exception is reported and reset, a Python error fails);
# the project sources are copied to META-INF/renpy.
# Arguments (PlannedLanguagePomBuildUpdater + RenpyPomClasspathArgumentAdder): sourceDir outputDir objectDir dependencyDir
# runtimeDir renpySdk flags artifactId failOnError --maven-classpath classpath
# (Ren'Py s2, 12-30: the merged unpack folder dependencyDir and runtimeDir are no longer used: the Maven class path and the
# root holding the project decide.)
# Environment: RENPY_CHECK (the checker source), RENPY_CHECK_CLASSES (a compiled checker folder, used when given),
# RENPY_CHECK_ROOT, RENPY_CHECK_RUNTIME, RENPY_CHECK_TIMEOUT, RENPY_KEEP_CHECK (see RenpyBuildCheck).
CHECK="${RENPY_CHECK:-G:/mnt/bc/mydev/work/allbinary_src/JavaAsXmlToLanguageLibraryM/planned_language_build/renpy/RenpyBuildCheck.java}"
[ -n "${6:-}" ] && export RENPY_SDK="$6"
ARGS=("$1" "$2" true "${9:-true}")
if [ "${10:-}" = "--maven-classpath" ]; then
    ARGS+=(--maven-classpath "${11:-}")
else
    echo "Ren'Py check: no --maven-classpath argument (pom without RenpyPomClasspathArgumentAdder)" >&2
    exit 1
fi
if [ -n "${RENPY_CHECK_CLASSES:-}" ]; then
    exec java -Xmx1g -cp "$RENPY_CHECK_CLASSES" RenpyBuildCheck "${ARGS[@]}"
fi
exec java -Xmx1g "$CHECK" "${ARGS[@]}"
