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
# package org.allbinary.logic.control.crypt.jcehelper

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.logic.control.crypt.jcehelper:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_AbCrypt():



        class AbCrypt:


            def __init__(self, algorithm: str, key: str) -> None:
                pass


            def encrypt(self, array: list[int]) -> list[int]:
                return None


            def decrypt(self, array: list[int]) -> list[int]:
                return None


            def mutilate(self, array: list[int]) -> list[int]:
                return None
        return locals()

    jr_module("org.allbinary.logic.control.crypt.jcehelper.AbCrypt", _jdefine_AbCrypt)

