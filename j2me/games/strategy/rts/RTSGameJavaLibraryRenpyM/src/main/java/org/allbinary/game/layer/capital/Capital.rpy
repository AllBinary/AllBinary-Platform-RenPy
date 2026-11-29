# 
# AllBinary Open License Version 1 
# Copyright (c) 2002 AllBinary 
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
# package org.allbinary.game.layer.capital

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.game.layer.capital:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_Capital():



        class Capital:

            def _init_fields(self) -> None:
                if "value" not in vars(self): self.value: int = 0


            def __init__(self) -> None:
                __class__._init_fields(self)


            def getTotalMoney(self) -> int:
                return self.value


            def removeMoney(self, points: int) -> None:
                self.value -= points


            def addMoney(self, points: int) -> None:
                self.value += points
        return locals()

    jr_module("org.allbinary.game.layer.capital.Capital", _jdefine_Capital)

