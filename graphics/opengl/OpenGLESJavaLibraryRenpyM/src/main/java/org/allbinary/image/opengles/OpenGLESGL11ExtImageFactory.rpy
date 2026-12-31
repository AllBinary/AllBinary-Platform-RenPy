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
# package org.allbinary.image.opengles

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.image.opengles:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_OpenGLESGL11ExtImageFactory():

        from java.lang.JavaRuntimeStatic import java_inherited_overloads
        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from org.allbinary.image.opengles.OpenGLImageFactory import OpenGLImageFactory


        @java_inherited_overloads
        class OpenGLESGL11ExtImageFactory(OpenGLImageFactory):

            def __init__(self) -> None:
                super().__init__()


            def getInstance(self, image: Image, bitmapFactory: PlatformBitmapBaseFactory, textureFactory: PlatformTextureBaseFactory) -> Image:
                from org.allbinary.image.opengles.OpenGLESGL11ExtImage import OpenGLESGL11ExtImage
                from javax.microedition.lcdui.Image import Image
                from org.allbinary.platform.graphics.PlatformBitmapBaseFactory import PlatformBitmapBaseFactory
                from org.allbinary.platform.opengles.PlatformTextureBaseFactory import PlatformTextureBaseFactory
                return OpenGLESGL11ExtImage(image, bitmapFactory, textureFactory)
        # from javax.microedition.lcdui.Image import Image
        # from org.allbinary.platform.graphics.PlatformBitmapBaseFactory import PlatformBitmapBaseFactory
        # from org.allbinary.platform.opengles.PlatformTextureBaseFactory import PlatformTextureBaseFactory
        return locals()

    jr_module("org.allbinary.image.opengles.OpenGLESGL11ExtImageFactory", _jdefine_OpenGLESGL11ExtImageFactory)

