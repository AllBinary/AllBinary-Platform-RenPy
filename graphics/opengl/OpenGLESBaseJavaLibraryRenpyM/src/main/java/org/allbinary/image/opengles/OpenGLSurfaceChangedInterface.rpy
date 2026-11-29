# Generated Code Do Not Modify
# package org.allbinary.image.opengles

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.image.opengles:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_OpenGLSurfaceChangedInterface():



        # Java interface
        class OpenGLSurfaceChangedInterface:


            # throws Exception
            def set(self, gl: GL) -> None:
                from javax.microedition.khronos.opengles.GL import GL
                raise NotImplementedError()
        # from javax.microedition.khronos.opengles.GL import GL
        return locals()

    jr_module("org.allbinary.image.opengles.OpenGLSurfaceChangedInterface", _jdefine_OpenGLSurfaceChangedInterface)

