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
# package org.allbinary.logic.communication.log.config.type

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.logic.communication.log.config.type:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_LogConfigType():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


        class LogConfigType:

            def _init_fields(self) -> None:
                if "name" not in vars(self): self.name: str = None
                if "description" not in vars(self): self.description: str = None


            def __init__(self, name: str, description: str) -> None:
                __class__._init_fields(self)
                self.name = name
                self.description = description


            def getName(self) -> str:
                return self.name


            def getDescription(self) -> str:
                return self.description


            def setName(self, value: str) -> None:
                self.name = value


            def setDescription(self, value: str) -> None:
                self.description = value
        return locals()

    jr_module("org.allbinary.logic.communication.log.config.type.LogConfigType", _jdefine_LogConfigType)

