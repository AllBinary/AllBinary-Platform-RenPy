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
# package org.allbinary.game.displayable.canvas

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.game.displayable.canvas:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_NullWaitGameRunnable():

        from java.lang.JavaRuntimeStatic import java_inherited_overloads
        from java.lang.JavaRuntimeStatic import lazy_static
        from org.allbinary.game.displayable.canvas.GameRunnable import GameRunnable


        @java_inherited_overloads
        class NullWaitGameRunnable(GameRunnable):
            instance: GameRunnable = None

            def __init__(self) -> None:
                super().__init__()


            @staticmethod
            def getInstance() -> GameRunnable:
                return NullWaitGameRunnable.instance


        def _NullWaitGameRunnable_instance() -> object:
            return NullWaitGameRunnable()

        lazy_static(NullWaitGameRunnable, "instance", _NullWaitGameRunnable_instance)
        return locals()

    jr_module("org.allbinary.game.displayable.canvas.NullWaitGameRunnable", _jdefine_NullWaitGameRunnable)

