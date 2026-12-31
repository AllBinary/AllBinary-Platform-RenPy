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

    def _jdefine_MouseActionScriptInputData():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


        class MouseActionScriptInputData:
            NAME: str = "MOUSE_ACTION_INPUT_NAME"
            BUTTONS: str = "MOUSE_ACTION_INPUT_BUTTONS"
            MOVE: str = "MOUSE_ACTION_INPUT_MOVE"
            MOVE_X: str = "MOUSE_ACTION_INPUT_MOVE_X"
            MOVE_Y: str = "MOUSE_ACTION_INPUT_MOVE_Y"


            def __init__(self) -> None:
                pass
        return locals()

    jr_module("org.allbinary.input.automation.actions.script.condition.processors.input.MouseActionScriptInputData", _jdefine_MouseActionScriptInputData)

