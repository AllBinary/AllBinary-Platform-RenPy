# Generated Code Do Not Modify
# package org.allbinary.business.advertisement

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.business.advertisement:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_AppNameLicensingAdConfiguration():

        from java.lang.JavaRuntimeStatic import java_inherited_overloads
        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from org.allbinary.business.advertisement.AdConfiguration import AdConfiguration


        @java_inherited_overloads
        class AppNameLicensingAdConfiguration(AdConfiguration):


            def __init__(self) -> None:
                from org.allbinary.logic.string.StringUtil import StringUtil
                super().__init__([StringUtil.getInstance().EMPTY_STRING, StringUtil.getInstance().EMPTY_STRING, StringUtil.getInstance().EMPTY_STRING])
        # from org.allbinary.logic.string.StringUtil import StringUtil
        return locals()

    jr_module("org.allbinary.business.advertisement.AppNameLicensingAdConfiguration", _jdefine_AppNameLicensingAdConfiguration)

