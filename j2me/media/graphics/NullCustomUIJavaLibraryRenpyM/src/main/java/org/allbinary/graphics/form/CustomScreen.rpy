# Generated Code Do Not Modify
# package org.allbinary.graphics.form

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.graphics.form:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_CustomScreen():

        from java.lang.JavaRuntimeStatic import java_inherited_overloads
        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from org.allbinary.graphics.form.CustomDisplayable import CustomDisplayable


        @java_inherited_overloads
        class CustomScreen(CustomDisplayable):

            def __init__(self) -> None:
                super().__init__()
            pass
        return locals()

    jr_module("org.allbinary.graphics.form.CustomScreen", _jdefine_CustomScreen)

