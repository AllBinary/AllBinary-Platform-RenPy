# 
# AllBinary Open License Version 1 
# Copyright (c) 2025 AllBinary 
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
# package org.allbinary.game.displayable.canvas

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.game.displayable.canvas:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_NullAllBinaryGameCanvas():

        from java.lang.JavaRuntimeStatic import lazy_static
        from org.allbinary.game.displayable.canvas.AllBinaryGameCanvasInterface import AllBinaryGameCanvasInterface


        class NullAllBinaryGameCanvas(AllBinaryGameCanvasInterface):
            NULL_ALLBINARY_GAME_CANVAS: NullAllBinaryGameCanvas = None


            def getLayerManager(self) -> AllBinaryGameLayerManager:
                from org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager
                raise RuntimeError()


            def addCommand(self, cmd: Command) -> None:
                from javax.microedition.lcdui.Command import Command
                raise RuntimeError()


            def getHeight(self) -> int:
                raise RuntimeError()


            def getWidth(self) -> int:
                raise RuntimeError()


            def removeCommand(self, cmd: Command) -> None:
                from javax.microedition.lcdui.Command import Command
                raise RuntimeError()


            def setCommandListener(self, l: CommandListener) -> None:
                from javax.microedition.lcdui.CommandListener import CommandListener
                raise RuntimeError()
        # from javax.microedition.lcdui.Command import Command
        # from javax.microedition.lcdui.CommandListener import CommandListener
        # from org.allbinary.game.layer.AllBinaryGameLayerManager import AllBinaryGameLayerManager


        def _NullAllBinaryGameCanvas_NULL_ALLBINARY_GAME_CANVAS() -> object:
            return NullAllBinaryGameCanvas()

        lazy_static(NullAllBinaryGameCanvas, "NULL_ALLBINARY_GAME_CANVAS", _NullAllBinaryGameCanvas_NULL_ALLBINARY_GAME_CANVAS)
        return locals()

    jr_module("org.allbinary.game.displayable.canvas.NullAllBinaryGameCanvas", _jdefine_NullAllBinaryGameCanvas)

