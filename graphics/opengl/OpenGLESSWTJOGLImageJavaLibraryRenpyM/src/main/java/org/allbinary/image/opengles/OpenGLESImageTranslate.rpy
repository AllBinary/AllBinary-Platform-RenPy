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
# package org.allbinary.image.opengles

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.image.opengles:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_OpenGLESImageTranslate():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from java.lang.JavaRuntimeStatic import lazy_static


        class OpenGLESImageTranslate:
            instance: OpenGLESImageTranslate = None


            @staticmethod
            def getInstance() -> OpenGLESImageTranslate:
                return OpenGLESImageTranslate.instance


            def translate(self, gl: GL10, openGLESImage: OpenGLESImage, x: float, y: float) -> None:
                from javax.microedition.khronos.opengles.GL10 import GL10
                openGLESImage.imageProcessor.translate(gl, x, y)


            def translate2(self, gl: GL10, openGLESImage: OpenGLESImage) -> None:
                from javax.microedition.khronos.opengles.GL10 import GL10
                pass
        # from javax.microedition.khronos.opengles.GL10 import GL10


        def _OpenGLESImageTranslate_instance() -> object:
            return OpenGLESImageTranslate()

        lazy_static(OpenGLESImageTranslate, "instance", _OpenGLESImageTranslate_instance)
        return locals()

    jr_module("org.allbinary.image.opengles.OpenGLESImageTranslate", _jdefine_OpenGLESImageTranslate)

