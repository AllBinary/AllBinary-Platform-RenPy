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

    def _jdefine_ProfileActionScriptInputFactory():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


        class ProfileActionScriptInputFactory:


            def __init__(self) -> None:
                pass


            # throws Exception
            @staticmethod
            def getInstance(node: Node) -> ProfileActionScriptInputInterface:
                from org.allbinary.input.automation.actions.script.condition.processors.input.KeyboardActionScriptInputData import KeyboardActionScriptInputData
                from org.allbinary.input.automation.actions.script.condition.processors.input.MouseActionScriptInputData import MouseActionScriptInputData
                from org.allbinary.input.automation.actions.script.condition.processors.input.MouseActionScriptInput import MouseActionScriptInput
                from org.allbinary.input.automation.actions.script.condition.processors.input.KeyboardActionScriptInput import KeyboardActionScriptInput
                from org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
                from org.w3c.dom.Node import Node
                profileActionScriptInputInterface: ProfileActionScriptInputInterface = None
                if DomSearchHelper.getNodeNoThrow(KeyboardActionScriptInputData.NAME, node.getChildNodes()) is not None:
                    profileActionScriptInputInterface = KeyboardActionScriptInput(node)
                elif DomSearchHelper.getNodeNoThrow(MouseActionScriptInputData.NAME, node.getChildNodes()) is not None:
                    profileActionScriptInputInterface = MouseActionScriptInput(node)
                else:
                    raise Exception("No Such ActionScript Input")
                return profileActionScriptInputInterface
        # from org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
        # from org.w3c.dom.Node import Node
        return locals()

    jr_module("org.allbinary.input.automation.actions.script.condition.processors.input.ProfileActionScriptInputFactory", _jdefine_ProfileActionScriptInputFactory)

