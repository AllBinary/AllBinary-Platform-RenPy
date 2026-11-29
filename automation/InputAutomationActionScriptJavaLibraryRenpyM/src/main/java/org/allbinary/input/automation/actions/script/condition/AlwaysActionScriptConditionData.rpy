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
# package org.allbinary.input.automation.actions.script.condition

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.input.automation.actions.script.condition:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_AlwaysActionScriptConditionData():



        class AlwaysActionScriptConditionData:
            NAME: str = "ALWAYS_ACTION_CONDITION_NAME"
            IS_ON: str = "ALWAYS_ACTION_CONDITION_IS_ON"


            def __init__(self) -> None:
                pass
        return locals()

    jr_module("org.allbinary.input.automation.actions.script.condition.AlwaysActionScriptConditionData", _jdefine_AlwaysActionScriptConditionData)

