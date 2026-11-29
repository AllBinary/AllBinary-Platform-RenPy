# 
# AllBinary Open License Version 1 
# Copyright (c) 2022 AllBinary 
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
# package org.allbinary.platform.graphics

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.platform.graphics:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_PlatformBitmapBase():



        class PlatformBitmapBase:


            def getImage(self) -> Image:
                from javax.microedition.lcdui.Image import Image
                from javax.microedition.lcdui.NullImage import NullImage
                return NullImage.NULL_IMAGE
        # from javax.microedition.lcdui.Image import Image
        # from javax.microedition.lcdui.NullImage import NullImage
        return locals()

    jr_module("org.allbinary.platform.graphics.PlatformBitmapBase", _jdefine_PlatformBitmapBase)

