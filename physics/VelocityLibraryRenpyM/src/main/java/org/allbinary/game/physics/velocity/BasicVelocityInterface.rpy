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
# package org.allbinary.game.physics.velocity

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.game.physics.velocity:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_BasicVelocityInterface():



        # Java interface
        class BasicVelocityInterface:


            def getVelocityXBasicDecimalP(self) -> BasicDecimal:
                from org.allbinary.logic.math.BasicDecimal import BasicDecimal
                raise NotImplementedError()


            def getVelocityYBasicDecimalP(self) -> BasicDecimal:
                from org.allbinary.logic.math.BasicDecimal import BasicDecimal
                raise NotImplementedError()


            def zero(self) -> None:
                raise NotImplementedError()


            def setVelocityWithBigDecimalAndDirection(self, magnitudeBasicDecimal: BasicDecimal, direction: Direction, otherDirection: Direction) -> None:
                from org.allbinary.direction.Direction import Direction
                from org.allbinary.logic.math.BasicDecimal import BasicDecimal
                raise NotImplementedError()


            def addVelocityWithBigDecimalAndDirection(self, magnitudeBasicDecimal: BasicDecimal, direction: Direction, otherDirection: Direction) -> None:
                from org.allbinary.direction.Direction import Direction
                from org.allbinary.logic.math.BasicDecimal import BasicDecimal
                raise NotImplementedError()


            def setVelocityWithDirection(self, magnitude: int, direction: Direction, otherDirection: Direction) -> None:
                from org.allbinary.direction.Direction import Direction
                raise NotImplementedError()


            def addVelocityWithDirection(self, magnitude: int, direction: Direction, otherDirection: Direction) -> None:
                from org.allbinary.direction.Direction import Direction
                raise NotImplementedError()


            def setVelocityWithBigDecimal(self, magnitudeBasicDecimal: BasicDecimal, angle: Angle, otherAngle: Angle) -> None:
                from org.allbinary.logic.math.BasicDecimal import BasicDecimal
                from org.allbinary.math.Angle import Angle
                raise NotImplementedError()


            def addVelocityWithBigDecimal(self, magnitudeBasicDecimal: BasicDecimal, angle: Angle, otherAngle: Angle) -> None:
                from org.allbinary.logic.math.BasicDecimal import BasicDecimal
                from org.allbinary.math.Angle import Angle
                raise NotImplementedError()


            def setVelocity(self, magnitude: int, angle: Angle, otherAngle: Angle) -> None:
                from org.allbinary.math.Angle import Angle
                raise NotImplementedError()


            def addVelocity(self, magnitude: int, angle: Angle, otherAngle: Angle) -> None:
                from org.allbinary.math.Angle import Angle
                raise NotImplementedError()


            def addVelocityi(self, magnitude: int, angle: int, otherAngle: int) -> None:
                raise NotImplementedError()
        # from org.allbinary.direction.Direction import Direction
        # from org.allbinary.logic.math.BasicDecimal import BasicDecimal
        # from org.allbinary.math.Angle import Angle
        return locals()

    jr_module("org.allbinary.game.physics.velocity.BasicVelocityInterface", _jdefine_BasicVelocityInterface)

