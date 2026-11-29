# 
# AllBinary Open License Version 1 
# Copyright (c) 2026 AllBinary 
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
# package org.allbinary.graphics

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.graphics:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_OpenGLBitmapConfig():



        class OpenGLBitmapConfig:

            def _init_fields(self) -> None:
                if "bitmapConfig" not in vars(self): self.bitmapConfig: Config = None


            def __init__(self, bitmapConfig: Config) -> None:
                from android.graphics.Bitmap import Bitmap
                __class__._init_fields(self)
                self.bitmapConfig = bitmapConfig
        # from android.graphics.Bitmap import Bitmap
        return locals()

    jr_module("org.allbinary.graphics.OpenGLBitmapConfig", _jdefine_OpenGLBitmapConfig)

