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
# package org.allbinary.graphics.opengles.shader

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.graphics.opengles.shader:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_NullOpenGLTextureProcessor():

        from java.lang.JavaRuntimeStatic import lazy_static


        class NullOpenGLTextureProcessor:
            instance: OpenGLObject3dProcessor = None


            @staticmethod
            def getInstance() -> OpenGLObject3dProcessor:
                return NullOpenGLTextureProcessor.instance


        def _NullOpenGLTextureProcessor_instance() -> object:
            from org.allbinary.graphics.opengles.shader.OpenGLObject3dProcessor import OpenGLObject3dProcessor
            return OpenGLObject3dProcessor()

        lazy_static(NullOpenGLTextureProcessor, "instance", _NullOpenGLTextureProcessor_instance)
        return locals()

    jr_module("org.allbinary.graphics.opengles.shader.NullOpenGLTextureProcessor", _jdefine_NullOpenGLTextureProcessor)

