#
# AllBinary Open License Version 1
# Copyright (c) 2022 AllBinary
# 
# By agreeing to this license you and any business entity you represent are
# legally bound to the AllBinary Open License Version 1 legal agreement.
# 
# You may obtain the AllBinary Open License Version 1 legal agreement from
# AllBinary or the root directory of AllBinary's AllBinary Platform repository.
# 
# Created By: Travis Berthelot
# 
# Generated Code Do Not Modify
# package org.allbinary.graphics.displayable.screen

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.graphics.displayable.screen:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_AboutCommandProcessor():

        from java.lang.JavaRuntimeStatic import lazy_static


        class AboutCommandProcessor:
            instance: AboutCommandProcessor = None


            @staticmethod
            def getInstance() -> AboutCommandProcessor:
                return AboutCommandProcessor.instance


            def process(self, midletCommandListener: CommandListener, command: Command, canvas: Canvas) -> None:
                from javax.microedition.lcdui.Canvas import Canvas
                from javax.microedition.lcdui.Command import Command
                from javax.microedition.lcdui.CommandListener import CommandListener
                midletCommandListener.commandAction(command, canvas)
        # from javax.microedition.lcdui.Canvas import Canvas
        # from javax.microedition.lcdui.Command import Command
        # from javax.microedition.lcdui.CommandListener import CommandListener


        def _AboutCommandProcessor_instance() -> object:
            return AboutCommandProcessor()

        lazy_static(AboutCommandProcessor, "instance", _AboutCommandProcessor_instance)
        return locals()

    jr_module("org.allbinary.graphics.displayable.screen.AboutCommandProcessor", _jdefine_AboutCommandProcessor)

