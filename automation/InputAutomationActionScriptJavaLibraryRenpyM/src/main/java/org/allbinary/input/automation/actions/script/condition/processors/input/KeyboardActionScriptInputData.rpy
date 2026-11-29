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

    def _jdefine_KeyboardActionScriptInputData():



        class KeyboardActionScriptInputData:
            NAME: str = "KEY_ACTION_INPUT_NAME"
            KEY: str = "KEY_ACTION_INPUT_KEY"
            DELAY_BETWEEN_KEYS: str = "KEY_ACTION_INPUT_DELAY_BETWEEN_KEYS"
            PRESS: str = "KEY_ACTION_INPUT_PRESS"
            RELEASE: str = "KEY_ACTION_INPUT_RELEASE"


            def __init__(self) -> None:
                pass
        return locals()

    jr_module("org.allbinary.input.automation.actions.script.condition.processors.input.KeyboardActionScriptInputData", _jdefine_KeyboardActionScriptInputData)

