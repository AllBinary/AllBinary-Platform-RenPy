# Generated Code Do Not Modify
# package org.allbinary.graph

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.graph:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_E():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from java.lang.JavaRuntimeStatic import lazy_static


        class E:
            e: E = None


            def newInstance(self) -> E:
                return E.e


        def _E_e() -> object:
            return E()

        lazy_static(E, "e", _E_e)
        return locals()

    jr_module("org.allbinary.graph.E", _jdefine_E)

