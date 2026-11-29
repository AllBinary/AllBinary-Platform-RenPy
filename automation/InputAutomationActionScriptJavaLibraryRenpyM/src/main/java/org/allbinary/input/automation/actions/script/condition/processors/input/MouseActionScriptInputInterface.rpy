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
# package org.allbinary.input.automation.actions.script.condition.processors.input

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.input.automation.actions.script.condition.processors.input:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_MouseActionScriptInputInterface():

        from java.lang.JavaRuntimeStatic import java_inherited_overloads
        from org.allbinary.input.automation.actions.script.condition.processors.input.ProfileActionScriptInputInterface import ProfileActionScriptInputInterface


        # Java interface
        @java_inherited_overloads
        class MouseActionScriptInputInterface(ProfileActionScriptInputInterface):


            def setPoint(self, point: Point) -> None:
                raise NotImplementedError()


            def getPoint(self) -> Point:
                raise NotImplementedError()


            def getButtonClicks(self) -> int:
                raise NotImplementedError()


            def setButtonClicks(self, buttons: int) -> None:
                raise NotImplementedError()


            def log(self) -> None:
                raise NotImplementedError()
        # from java.awt.Point import Point
        return locals()

    jr_module("org.allbinary.input.automation.actions.script.condition.processors.input.MouseActionScriptInputInterface", _jdefine_MouseActionScriptInputInterface)

