# Generated Code Do Not Modify
# package org.allbinary.graphics.opengles

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.graphics.opengles:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_OpenGLThreadUtil():

        from java.lang.JavaRuntimeStatic import lazy_static


        class OpenGLThreadUtil:
            instance: OpenGLThreadUtil = None


            @staticmethod
            def getInstance() -> OpenGLThreadUtil:
                return OpenGLThreadUtil.instance


            def set(self, glSurfaceView: object) -> None:
                pass


            def onPause(self) -> None:
                pass


            def onResume(self) -> None:
                pass


        def _OpenGLThreadUtil_instance() -> object:
            return OpenGLThreadUtil()

        lazy_static(OpenGLThreadUtil, "instance", _OpenGLThreadUtil_instance)
        return locals()

    jr_module("org.allbinary.graphics.opengles.OpenGLThreadUtil", _jdefine_OpenGLThreadUtil)

