# 
# AllBinary Open License Version 1 
# Copyright (c) 2025 AllBinary 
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
# package org.allbinary.animation.text

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.animation.text:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_TextInterface():



        # Java interface
        class TextInterface:


            def setTextWithOnMeasure(self, text: str, textChangeListener: TextChangeListener) -> None:
                raise NotImplementedError()


            def getText(self) -> str:
                raise NotImplementedError()


            def setText(self, text: str) -> None:
                raise NotImplementedError()


            def getFontHeight(self) -> int:
                raise NotImplementedError()


            def getWidth(self) -> int:
                raise NotImplementedError()
        return locals()

    jr_module("org.allbinary.animation.text.TextInterface", _jdefine_TextInterface)

