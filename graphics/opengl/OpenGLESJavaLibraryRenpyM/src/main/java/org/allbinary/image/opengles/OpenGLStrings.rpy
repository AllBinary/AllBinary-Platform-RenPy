# Generated Code Do Not Modify
# package org.allbinary.image.opengles

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.image.opengles:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_OpenGLStrings():

        from java.lang.JavaRuntimeStatic import lazy_static


        class OpenGLStrings:
            instance: OpenGLStrings = None

            def _init_fields(self) -> None:
                self.GL_ERROR_LABEL: str = "GLError: "
                self.SET: str = "set(GL10)"

            def __init__(self) -> None:
                __class__._init_fields(self)


            @staticmethod
            def getInstance() -> OpenGLStrings:
                return OpenGLStrings.instance


        def _OpenGLStrings_instance() -> object:
            return OpenGLStrings()

        lazy_static(OpenGLStrings, "instance", _OpenGLStrings_instance)
        return locals()

    jr_module("org.allbinary.image.opengles.OpenGLStrings", _jdefine_OpenGLStrings)

