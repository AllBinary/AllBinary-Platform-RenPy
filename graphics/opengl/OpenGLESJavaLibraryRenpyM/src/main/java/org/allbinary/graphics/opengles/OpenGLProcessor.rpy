# Generated Code Do Not Modify
# package org.allbinary.graphics.opengles

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.graphics.opengles:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_OpenGLProcessor():



        class OpenGLProcessor:

            def _init_fields(self) -> None:
                from org.allbinary.logic.communication.log.LogUtil import LogUtil
                from org.allbinary.string.CommonStrings import CommonStrings
                self.logUtil: LogUtil = LogUtil.getInstance()
                self.commonStrings: CommonStrings = CommonStrings.getInstance()

            def __init__(self) -> None:
                __class__._init_fields(self)


            def process(self, gl: GL10) -> None:
                from javax.microedition.khronos.opengles.GL10 import GL10
                pass
        # from javax.microedition.khronos.opengles.GL10 import GL10
        # from org.allbinary.logic.communication.log.LogUtil import LogUtil
        # from org.allbinary.string.CommonStrings import CommonStrings
        return locals()

    jr_module("org.allbinary.graphics.opengles.OpenGLProcessor", _jdefine_OpenGLProcessor)

