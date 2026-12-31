# Generated Code Do Not Modify
# package org.platform.opengl

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.platform.opengl:
    from __future__ import annotations
    from allbinary_renpy import jr_module, jr_publish

    def _jdefine_OpenGLTextureFactory():

        from java.lang.JavaRuntimeStatic import java_inherited_overloads
        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from java.lang.JavaRuntimeStatic import lazy_static
        from org.allbinary.platform.opengles.PlatformTextureBaseFactory import PlatformTextureBaseFactory


        @java_inherited_overloads
        class OpenGLTextureFactory(PlatformTextureBaseFactory):
            instance: OpenGLTextureFactory = None
            def _java_defaults(self):
                vars(self).setdefault("gluUtils", None)

            def _init_fields(self) -> None:
                self.gluUtils: OpenGLGLUUtils = OpenGLGLUUtils.getInstance()


            @staticmethod
            def getInstance() -> OpenGLTextureFactory:
                return OpenGLTextureFactory.instance


            def __init__(self) -> None:
                __class__._java_defaults(self)
                super().__init__()
                __class__._init_fields(self)


            def load(self, gl: GL10, target: int, level: int, image: Image, border: int, flip: bool) -> None:
                from javax.microedition.khronos.opengles.GL10 import GL10
                from javax.microedition.lcdui.Image import Image
                raise RuntimeError()
        # from javax.microedition.khronos.opengles.GL10 import GL10
        # from javax.microedition.lcdui.Image import Image
        jr_publish("org.platform.opengl.OpenGLTextureFactory", locals())
        from org.platform.opengl.OpenGLGLUUtils import OpenGLGLUUtils


        def _OpenGLTextureFactory_instance() -> object:
            return OpenGLTextureFactory()

        lazy_static(OpenGLTextureFactory, "instance", _OpenGLTextureFactory_instance)
        return locals()

    jr_module("org.platform.opengl.OpenGLTextureFactory", _jdefine_OpenGLTextureFactory)

