# Generated Code Do Not Modify
# package org.allbinary.device

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.device:
    from __future__ import annotations
    from allbinary_renpy import jr_module, jr_publish

    def _jdefine_OpenGLESGraphics():

        from java.lang.JavaRuntimeStatic import java_inherited_overloads
        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from java.lang.JavaRuntimeStatic import java_bases
        from javax.microedition.lcdui.Graphics import Graphics
        from org.allbinary.image.opengles.OpenGLSurfaceChangedInterface import OpenGLSurfaceChangedInterface
        from org.allbinary.device.GraphicsInterface import GraphicsInterface


        @java_inherited_overloads
        class OpenGLESGraphics(*java_bases(Graphics, OpenGLSurfaceChangedInterface, GraphicsInterface)):
            def _java_defaults(self):
                vars(self).setdefault("commonStrings", None)
                vars(self).setdefault("gl", None)

            def _init_fields(self) -> None:
                from org.allbinary.string.CommonStrings import CommonStrings
                self.commonStrings: CommonStrings = CommonStrings.getInstance()
                self.gl: GL10 = NullGL10.NULL_GL10


            def __init__(self) -> None:
                __class__._java_defaults(self)
                super().__init__()
                __class__._init_fields(self)


            def updateGL(self, gl: GL) -> None:
                from javax.microedition.khronos.opengles.GL import GL
                pass


            def set(self, gl: GL) -> None:
                from javax.microedition.khronos.opengles.GL import GL
                pass


            # throws Exception
            def init(self) -> None:
                pass


            # throws Exception
            def update(self) -> None:
                pass


            def setOrthoginalMode(self) -> None:
                pass


            def setCameraMode(self) -> None:
                pass


            def getGl10(self) -> GL10:
                from javax.microedition.khronos.opengles.GL10 import GL10
                return self.gl


            def setFontDebug(self, font: Font, fontDebug: FontDebugBase) -> None:
                from javax.microedition.lcdui.Font import Font
                from org.allbinary.graphics.font.FontDebugBase import FontDebugBase
                raise RuntimeError()
        # from javax.microedition.khronos.opengles.GL import GL
        # from javax.microedition.khronos.opengles.GL10 import GL10
        # from javax.microedition.lcdui.Font import Font
        # from org.allbinary.graphics.font.FontDebugBase import FontDebugBase
        # from org.allbinary.string.CommonStrings import CommonStrings
        jr_publish("org.allbinary.device.OpenGLESGraphics", locals())
        from org.allbinary.device.NullGL10 import NullGL10
        return locals()

    jr_module("org.allbinary.device.OpenGLESGraphics", _jdefine_OpenGLESGraphics)

