# Generated Code Do Not Modify
# package javax.microedition.lcdui

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in javax.microedition.lcdui:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_NullCommandListener():

        from java.lang.JavaRuntimeStatic import lazy_static
        from javax.microedition.lcdui.CommandListener import CommandListener


        class NullCommandListener(CommandListener):
            NULL_COMMAND_LISTENER: NullCommandListener = None


            def commandAction(self, c: Command, d: Displayable) -> None:
                pass


        def _NullCommandListener_NULL_COMMAND_LISTENER() -> object:
            return NullCommandListener()

        lazy_static(NullCommandListener, "NULL_COMMAND_LISTENER", _NullCommandListener_NULL_COMMAND_LISTENER)
        return locals()

    jr_module("javax.microedition.lcdui.NullCommandListener", _jdefine_NullCommandListener)

