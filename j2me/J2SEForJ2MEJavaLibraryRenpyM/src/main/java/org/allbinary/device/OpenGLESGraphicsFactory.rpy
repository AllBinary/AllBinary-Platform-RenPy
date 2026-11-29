# Generated Code Do Not Modify
# package org.allbinary.device

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.device:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_OpenGLESGraphicsFactory():



        class OpenGLESGraphicsFactory:


            def getOpenGLESGraphicsInstance(self) -> OpenGLESGraphics:
                from org.allbinary.device.OpenGLESNullGraphicsFactory import OpenGLESNullGraphicsFactory
                return OpenGLESNullGraphicsFactory.getInstance()
        return locals()

    jr_module("org.allbinary.device.OpenGLESGraphicsFactory", _jdefine_OpenGLESGraphicsFactory)

