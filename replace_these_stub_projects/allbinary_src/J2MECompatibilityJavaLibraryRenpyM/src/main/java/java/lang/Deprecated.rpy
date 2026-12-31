# Generated Code Do Not Modify
# package java.lang

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in java.lang:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_Deprecated():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


        #J2SE to J2ME compatibility
        class Deprecated:
            pass
        return locals()

    jr_module("java.lang.Deprecated", _jdefine_Deprecated)

