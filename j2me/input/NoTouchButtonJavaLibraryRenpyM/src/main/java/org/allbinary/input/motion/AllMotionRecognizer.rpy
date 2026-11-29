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
# package org.allbinary.input.motion

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.input.motion:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_AllMotionRecognizer():



        class AllMotionRecognizer:
            index: int = 0

            def _init_fields(self) -> None:
                if "id" not in vars(self): self.id: int = 0


            def __init__(self) -> None:
                __class__._init_fields(self)
                self.id = ((setattr(AllMotionRecognizer, "index", AllMotionRecognizer.index + 1) or AllMotionRecognizer.index) - 1)


            # throws Exception
            def processStartMotionEvent(self, x: int, y: int, deviceId: int, modifiers: int) -> None:
                pass


            # throws Exception
            def processEndMotionEvent(self, x: int, y: int, deviceId: int, modifiers: int) -> None:
                pass


            # throws Exception
            def processDraggedMotionEvent(self, x: int, y: int, deviceId: int, modifiers: int) -> None:
                pass


            # throws Exception
            def processMovedMotionEvent(self, x: int, y: int, deviceId: int, modifiers: int) -> None:
                pass


            # throws Exception
            def processScrolledMotionEvent(self, x: int, y: int, deviceId: int, modifiers: int) -> None:
                pass


            def getId(self) -> int:
                return self.id
        return locals()

    jr_module("org.allbinary.input.motion.AllMotionRecognizer", _jdefine_AllMotionRecognizer)

