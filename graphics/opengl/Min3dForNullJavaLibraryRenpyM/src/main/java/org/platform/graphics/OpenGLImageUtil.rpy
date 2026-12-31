# Generated Code Do Not Modify
# package org.platform.graphics

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.platform.graphics:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_OpenGLImageUtil():

        from java.lang.JavaRuntimeStatic import java_inherited_overloads
        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from java.lang.JavaRuntimeStatic import lazy_static
        from org.allbinary.image.opengles.OpenGLImageUtilBase import OpenGLImageUtilBase


        @java_inherited_overloads
        class OpenGLImageUtil(OpenGLImageUtilBase):
            instance: OpenGLImageUtil = None

            def __init__(self) -> None:
                super().__init__()


            @staticmethod
            def getInstance() -> OpenGLImageUtil:
                return OpenGLImageUtil.instance


        def _OpenGLImageUtil_instance() -> object:
            return OpenGLImageUtil()

        lazy_static(OpenGLImageUtil, "instance", _OpenGLImageUtil_instance)
        return locals()

    jr_module("org.platform.graphics.OpenGLImageUtil", _jdefine_OpenGLImageUtil)

