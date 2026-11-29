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
# package org.allbinary

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_J2MEUtil():



        class J2MEUtil:


            def __init__(self) -> None:
                pass


            @staticmethod
            def isJ2ME() -> bool:
                return False


            @staticmethod
            def isJ2SE() -> bool:
                return False


            @staticmethod
            def isHTML() -> bool:
                return False
        return locals()

    jr_module("org.allbinary.J2MEUtil", _jdefine_J2MEUtil)

