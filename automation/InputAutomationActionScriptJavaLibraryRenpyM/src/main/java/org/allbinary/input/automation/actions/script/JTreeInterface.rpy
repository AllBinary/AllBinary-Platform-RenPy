# Generated Code Do Not Modify
# package org.allbinary.input.automation.actions.script

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.input.automation.actions.script:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_JTreeInterface():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


        # Java interface
        class JTreeInterface:


            def updateJTree(self) -> None:
                raise NotImplementedError()


            def getActionScriptJTree(self) -> JTree:
                raise NotImplementedError()
        # from javax.swing.JTree import JTree
        return locals()

    jr_module("org.allbinary.input.automation.actions.script.JTreeInterface", _jdefine_JTreeInterface)

