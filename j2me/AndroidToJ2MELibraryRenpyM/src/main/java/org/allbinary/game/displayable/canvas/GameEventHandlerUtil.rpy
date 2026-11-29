#
# AllBinary Open License Version 1
# Copyright (c) 2011 AllBinary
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

    def _jdefine_GameEventHandlerUtil():



        class GameEventHandlerUtil:


            @staticmethod
            def removeAllListeners() -> None:
                from org.allbinary.android.input.motion.GameInputMotionEventProcessorFactory import GameInputMotionEventProcessorFactory
                from org.allbinary.game.input.event.GameKeyEventHandler import GameKeyEventHandler
                from org.allbinary.input.motion.gesture.observer.BasicMotionGesturesHandler import BasicMotionGesturesHandler
                BasicMotionGesturesHandler.getInstance().removeAllListeners()
                GameKeyEventHandler.getInstance().removeAllListeners()
                GameInputMotionEventProcessorFactory.getInstance().addListener()
        # from org.allbinary.android.input.motion.GameInputMotionEventProcessorFactory import GameInputMotionEventProcessorFactory
        # from org.allbinary.game.input.event.GameKeyEventHandler import GameKeyEventHandler
        # from org.allbinary.input.motion.gesture.observer.BasicMotionGesturesHandler import BasicMotionGesturesHandler
        return locals()

    jr_module("org.allbinary.game.displayable.canvas.GameEventHandlerUtil", _jdefine_GameEventHandlerUtil)

