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
# package org.allbinary.game.configuration

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.game.configuration:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_GameSpeed():

        from java.lang.JavaRuntimeStatic import lazy_static


        class GameSpeed:
            instance: GameSpeed = None


            def getSpeed(self) -> int:
                from org.allbinary.game.configuration.GameConfigurationCentral import GameConfigurationCentral
                speedGameConfiguration: GameConfiguration = GameConfigurationCentral.getInstance().SPEED
                return (int(speedGameConfiguration.getMaxValue()) - int(speedGameConfiguration.getValue()) + 1)


            def getDelay(self) -> int:
                from org.allbinary.game.configuration.GameConfigurationCentral import GameConfigurationCentral
                speedGameConfiguration: GameConfiguration = GameConfigurationCentral.getInstance().SPEED
                return 19 * (int(speedGameConfiguration.getMaxValue()) - int(speedGameConfiguration.getValue()))


            @staticmethod
            def getInstance() -> GameSpeed:
                return GameSpeed.instance


        def _GameSpeed_instance() -> object:
            return GameSpeed()

        lazy_static(GameSpeed, "instance", _GameSpeed_instance)
        return locals()

    jr_module("org.allbinary.game.configuration.GameSpeed", _jdefine_GameSpeed)

