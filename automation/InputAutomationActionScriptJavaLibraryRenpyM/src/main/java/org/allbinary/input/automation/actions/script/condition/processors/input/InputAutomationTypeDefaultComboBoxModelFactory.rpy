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

    def _jdefine_InputAutomationTypeDefaultComboBoxModelFactory():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


        class InputAutomationTypeDefaultComboBoxModelFactory:


            def __init__(self) -> None:
                pass


            # throws Exception
            @staticmethod
            def getInstance() -> DefaultComboBoxModel:
                from java.util.Set import Set
                from org.allbinary.input.automation.robot.InputRobotFactory import InputRobotFactory
                defaultComboBoxModel: DefaultComboBoxModel = DefaultComboBoxModel()
                set: Set = InputRobotFactory.getInstance().get().keySet()
                nameArray: list[object] = set.toArray()
                size: int = len(nameArray)
                for index in range(0, size):
                    defaultComboBoxModel.addElement(nameArray[index])
                return defaultComboBoxModel
        # from java.util.Set import Set
        # from javax.swing.DefaultComboBoxModel import DefaultComboBoxModel
        # from org.allbinary.input.automation.robot.InputRobotFactory import InputRobotFactory
        return locals()

    jr_module("org.allbinary.input.automation.actions.script.condition.processors.input.InputAutomationTypeDefaultComboBoxModelFactory", _jdefine_InputAutomationTypeDefaultComboBoxModelFactory)

