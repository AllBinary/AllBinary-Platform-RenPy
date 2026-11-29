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
# package org.allbinary.graphics.opengles

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.graphics.opengles:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_OpenGLVUtilBase():



        class OpenGLVUtilBase:


            def glTexEnvix(self, gl: GL10, target: int, pname: int, param: int) -> None:
                from javax.microedition.khronos.opengles.GL10 import GL10
                pass


            def glTexParameterix(self, gl: GL10, target: int, pname: int, param: int) -> None:
                from javax.microedition.khronos.opengles.GL10 import GL10
                pass


            def glGenerateMipmap(self, gl: GL10, textureId: int, target: int, generateMipMap: bool) -> None:
                from javax.microedition.khronos.opengles.GL10 import GL10
                pass
        # from javax.microedition.khronos.opengles.GL10 import GL10
        return locals()

    jr_module("org.allbinary.graphics.opengles.OpenGLVUtilBase", _jdefine_OpenGLVUtilBase)

