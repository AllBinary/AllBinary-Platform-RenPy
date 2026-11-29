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
# package org.allbinary.direction

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.direction:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_DirectionalInterface():



        # Java interface
        class DirectionalInterface:


            def setFrameByDirection(self, direction: Direction) -> None:
                raise NotImplementedError()


            def setFrameToAngle(self, angle: Angle) -> None:
                from org.allbinary.math.Angle import Angle
                raise NotImplementedError()


            def adjustFrameToAngle(self, newAngle: Angle) -> None:
                from org.allbinary.math.Angle import Angle
                raise NotImplementedError()


            def adjustFrame(self, angle: int) -> None:
                raise NotImplementedError()
        # from org.allbinary.math.Angle import Angle
        return locals()

    jr_module("org.allbinary.direction.DirectionalInterface", _jdefine_DirectionalInterface)

