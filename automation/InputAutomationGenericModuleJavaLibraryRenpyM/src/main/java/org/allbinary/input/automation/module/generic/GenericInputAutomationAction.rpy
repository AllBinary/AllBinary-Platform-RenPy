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
# package org.allbinary.input.automation.module.generic

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.input.automation.module.generic:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_GenericInputAutomationAction():

        from org.allbinary.input.automation.module.InputAutomationActionInterface import InputAutomationActionInterface


        class GenericInputAutomationAction(InputAutomationActionInterface):


            def __init__(self) -> None:
                pass


            # throws Exception
            def test(self) -> None:
                pass


            def getInputRobotInterfaceArray(self) -> list[InputRobotInterface]:
                from org.allbinary.input.automation.robot.InputRobotInterface import InputRobotInterface
                return None
        # from org.allbinary.input.automation.robot.InputRobotInterface import InputRobotInterface
        return locals()

    jr_module("org.allbinary.input.automation.module.generic.GenericInputAutomationAction", _jdefine_GenericInputAutomationAction)

