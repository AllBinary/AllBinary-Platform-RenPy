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
# package org.allbinary.game.resource

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.game.resource:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_ResourceLoadingLevel():



        class ResourceLoadingLevel:

            def _init_fields(self) -> None:
                if "name" not in vars(self): self.name: str = None
                if "level" not in vars(self): self.level: int = 0


            def __init__(self, name: str, level: int) -> None:
                __class__._init_fields(self)
                self.name = name
                self.level = level


            def getLevel(self) -> int:
                return self.level


            def getName(self) -> str:
                return self.name
        return locals()

    jr_module("org.allbinary.game.resource.ResourceLoadingLevel", _jdefine_ResourceLoadingLevel)

