# Generated Code Do Not Modify
# package org.eclipse.swt.graphics

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.eclipse.swt.graphics:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_Resource():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


        class Resource:


            def dispose(self) -> None:
                pass


            def isDisposed(self) -> bool:
                return False
        return locals()

    jr_module("org.eclipse.swt.graphics.Resource", _jdefine_Resource)

