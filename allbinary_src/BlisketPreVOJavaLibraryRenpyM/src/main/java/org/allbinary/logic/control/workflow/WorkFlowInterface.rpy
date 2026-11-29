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
# package org.allbinary.logic.control.workflow

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.logic.control.workflow:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_WorkFlowInterface():



        #extends ValidationComponentInterface, ValidationInterface, ComponentInterface, DomNodeInterface, DataMappingInterface
        # Java interface
        class WorkFlowInterface:


            # throws Exception
            def getName(self) -> str:
                raise NotImplementedError()


            # throws Exception
            def process(self) -> int:
                raise NotImplementedError()
        return locals()

    jr_module("org.allbinary.logic.control.workflow.WorkFlowInterface", _jdefine_WorkFlowInterface)

