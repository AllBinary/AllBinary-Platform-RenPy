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

    def _jdefine_KeyNameDefaultComboBoxModelFactory():



        class KeyNameDefaultComboBoxModelFactory:


            def __init__(self) -> None:
                pass


            @staticmethod
            def getInstance() -> DefaultComboBoxModel:
                from org.allbinary.input.KeySingletonFactory import KeySingletonFactory
                defaultComboBoxModel: DefaultComboBoxModel = DefaultComboBoxModel()
                keyArray: list[int] = KeySingletonFactory.getArray()
                for index in range(0, len(keyArray)):
                    keyAsString: str = KeyEvent.getKeyText(keyArray[index])
                    defaultComboBoxModel.addElement(keyAsString)
                return defaultComboBoxModel
        # from java.awt.event.KeyEvent import KeyEvent
        # from javax.swing.DefaultComboBoxModel import DefaultComboBoxModel
        # from org.allbinary.input.KeySingletonFactory import KeySingletonFactory
        return locals()

    jr_module("org.allbinary.input.automation.actions.script.condition.processors.input.KeyNameDefaultComboBoxModelFactory", _jdefine_KeyNameDefaultComboBoxModelFactory)

