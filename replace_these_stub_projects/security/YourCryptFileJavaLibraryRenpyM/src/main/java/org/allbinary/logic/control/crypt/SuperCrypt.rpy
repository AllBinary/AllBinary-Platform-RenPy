# Generated Code Do Not Modify
# package org.allbinary.logic.control.crypt

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.logic.control.crypt:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_SuperCrypt():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


        class SuperCrypt:
            KEYMAX: int = 0


            def __init__(self, key: int) -> None:
                pass


            def encrypt(self, value: str) -> str:
                return None


            def decrypt(self, value: str) -> str:
                return None
        return locals()

    jr_module("org.allbinary.logic.control.crypt.SuperCrypt", _jdefine_SuperCrypt)

