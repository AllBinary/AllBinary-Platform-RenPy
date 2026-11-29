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
# package org.allbinary.game.health

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.game.health:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_HealthInterface():



        # Java interface
        class HealthInterface:


            def isAlive(self) -> bool:
                raise NotImplementedError()


            def damage(self, ahealth: int) -> None:
                raise NotImplementedError()


            def heal(self, ahealth: int) -> None:
                raise NotImplementedError()


            def healMax(self) -> None:
                raise NotImplementedError()


            def getMaxHealth(self) -> int:
                raise NotImplementedError()


            def setMaxHealth(self, maxHealth: int) -> None:
                raise NotImplementedError()


            def getHealth(self) -> int:
                raise NotImplementedError()


            def addListener(self, healthListenerInterface: HealthListenerInterface) -> None:
                raise NotImplementedError()
        return locals()

    jr_module("org.allbinary.game.health.HealthInterface", _jdefine_HealthInterface)

