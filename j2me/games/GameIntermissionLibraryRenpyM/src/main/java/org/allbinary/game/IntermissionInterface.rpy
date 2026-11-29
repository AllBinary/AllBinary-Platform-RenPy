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
# package org.allbinary.game

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.game:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_IntermissionInterface():



        # Java interface
        class IntermissionInterface:


            def getTimeDelayHelper(self) -> TimeDelayHelper:
                from org.allbinary.time.TimeDelayHelper import TimeDelayHelper
                raise NotImplementedError()


            def isEnabled(self) -> bool:
                raise NotImplementedError()


            def setEnabled(self, value: bool) -> None:
                raise NotImplementedError()


            def setListener(self, enableListener: IntermissionEnableListenerInterface) -> None:
                raise NotImplementedError()
        # from org.allbinary.time.TimeDelayHelper import TimeDelayHelper
        return locals()

    jr_module("org.allbinary.game.IntermissionInterface", _jdefine_IntermissionInterface)

