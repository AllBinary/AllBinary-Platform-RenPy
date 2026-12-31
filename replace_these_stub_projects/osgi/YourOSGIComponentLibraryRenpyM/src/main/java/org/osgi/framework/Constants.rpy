# Generated Code Do Not Modify
# package org.osgi.framework

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.osgi.framework:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_Constants():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from java.lang.JavaRuntimeStatic import lazy_static


        # Java interface
        class Constants:
            BUNDLE_SYMBOLICNAME: str = None
        # from org.allbinary.logic.string.StringUtil import StringUtil


        def _Constants_BUNDLE_SYMBOLICNAME() -> object:
            from org.allbinary.logic.string.StringUtil import StringUtil
            return StringUtil.getInstance().EMPTY_STRING

        lazy_static(Constants, "BUNDLE_SYMBOLICNAME", _Constants_BUNDLE_SYMBOLICNAME)
        return locals()

    jr_module("org.osgi.framework.Constants", _jdefine_Constants)

