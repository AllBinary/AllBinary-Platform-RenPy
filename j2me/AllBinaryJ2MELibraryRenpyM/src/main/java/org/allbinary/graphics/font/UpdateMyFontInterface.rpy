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
# package org.allbinary.graphics.font

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.graphics.font:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_UpdateMyFontInterface():



        # Java interface
        class UpdateMyFontInterface:


            def updateMeasurement(self, graphics: Graphics) -> None:
                from javax.microedition.lcdui.Graphics import Graphics
                raise NotImplementedError()
        # from javax.microedition.lcdui.Graphics import Graphics
        return locals()

    jr_module("org.allbinary.graphics.font.UpdateMyFontInterface", _jdefine_UpdateMyFontInterface)

