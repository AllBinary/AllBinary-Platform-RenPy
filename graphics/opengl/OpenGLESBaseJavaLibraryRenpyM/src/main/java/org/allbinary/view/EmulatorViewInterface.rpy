# Generated Code Do Not Modify
# package org.allbinary.view

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.view:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_EmulatorViewInterface():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


        # Java interface
        class EmulatorViewInterface:


            def setMidlet(self, midlet: MIDlet) -> None:
                from javax.microedition.midlet.MIDlet import MIDlet
                raise NotImplementedError()


            def onEmulatorInitComplete(self, midletActivity: object) -> None:
                raise NotImplementedError()


            def onSetDisplayable(self, displayable: Displayable) -> None:
                from javax.microedition.lcdui.Displayable import Displayable
                raise NotImplementedError()
        # from javax.microedition.lcdui.Displayable import Displayable
        # from javax.microedition.midlet.MIDlet import MIDlet
        return locals()

    jr_module("org.allbinary.view.EmulatorViewInterface", _jdefine_EmulatorViewInterface)

