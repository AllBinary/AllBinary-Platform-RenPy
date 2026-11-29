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
# package bundle.input.automation.robot

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in bundle.input.automation.robot:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_InputAutomationRobotChangeListener():



        # Java interface
        class InputAutomationRobotChangeListener:


            def onAdd(self, inputAutomationRobotChangeEvent: InputAutomationRobotChangeEvent) -> None:
                from org.allbinary.input.automation.robot.osgi.InputAutomationRobotChangeEvent import InputAutomationRobotChangeEvent
                raise NotImplementedError()


            def onRemove(self, inputAutomationRobotChangeEvent: InputAutomationRobotChangeEvent) -> None:
                from org.allbinary.input.automation.robot.osgi.InputAutomationRobotChangeEvent import InputAutomationRobotChangeEvent
                raise NotImplementedError()
        # from org.allbinary.input.automation.robot.osgi.InputAutomationRobotChangeEvent import InputAutomationRobotChangeEvent
        return locals()

    jr_module("bundle.input.automation.robot.InputAutomationRobotChangeListener", _jdefine_InputAutomationRobotChangeListener)

