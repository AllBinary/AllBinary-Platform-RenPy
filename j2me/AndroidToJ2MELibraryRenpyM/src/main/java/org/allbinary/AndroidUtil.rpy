#
# AllBinary Open License Version 1
# Copyright (c) 2011 AllBinary
# 
# By agreeing to this license you and any business entity you represent are
# legally bound to the AllBinary Open License Version 1 legal agreement.
# 
# You may obtain the AllBinary Open License Version 1 legal agreement from
# AllBinary or the root directory of AllBinary's AllBinary Platform repository.
# 
# Created By: Travis Berthelot
#  
# Generated Code Do Not Modify
# package org.allbinary

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_AndroidUtil():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
        from java.lang.JavaRuntimeStatic import lazy_static


        class AndroidUtil:
            NULL_ACTIVITY: Activity = None
            version: int = None


            @staticmethod
            def isMemoryRestrictive() -> bool:
                if AndroidUtil.version < 30:
                    return True
                return False


            @staticmethod
            def isAndroid() -> bool:
                return True
        # from android.app.Activity import Activity
        # from android.os.Build import Build


        def _AndroidUtil_NULL_ACTIVITY() -> object:
            from android.app.Activity import Activity
            return Activity()

        lazy_static(AndroidUtil, "NULL_ACTIVITY", _AndroidUtil_NULL_ACTIVITY)

        def _AndroidUtil_version() -> object:
            from android.os.Build import Build
            return java_parse_int(Build.VERSION.SDK, 10)

        lazy_static(AndroidUtil, "version", _AndroidUtil_version)
        return locals()

    jr_module("org.allbinary.AndroidUtil", _jdefine_AndroidUtil)

