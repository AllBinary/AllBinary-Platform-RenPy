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
# package org.allbinary.graphics.color

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.graphics.color:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_ColorLevel():



        class ColorLevel:
            COLOR_MASK: int = 0x00FFFFFF
            MIN: int = 0x44
            AVG: int = 0x77
            LIGHT: int = 0xAA
            HIGH: int = 0xEE


            def __init__(self) -> None:
                pass
        return locals()

    jr_module("org.allbinary.graphics.color.ColorLevel", _jdefine_ColorLevel)

