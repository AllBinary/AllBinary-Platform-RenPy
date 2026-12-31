# 
# AllBinary Open License Version 1 
# Copyright (c) 2022 AllBinary 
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
# package org.allbinary.game.displayable

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.game.displayable:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_RepaintRunnable():

        from java.lang.JavaRuntimeStatic import java_inherited_overloads
        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from org.allbinary.thread.ARunnable import ARunnable


        @java_inherited_overloads
        class RepaintRunnable(ARunnable):
            def _java_defaults(self):
                vars(self).setdefault("canvas", None)

            def _init_fields(self) -> None:
                if "canvas" not in vars(self): self.canvas: Canvas = None


            def __init__(self, canvas: Canvas) -> None:
                __class__._java_defaults(self)
                from javax.microedition.lcdui.Canvas import Canvas
                super().__init__()
                __class__._init_fields(self)
                self.canvas = canvas


            def run(self) -> None:
                from org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
                from org.allbinary.logic.communication.log.LogUtil import LogUtil
                from org.allbinary.string.CommonStrings import CommonStrings
                try:
                    self.canvas.repaint()
                    DisplayInfoSingleton.getInstance().process()
                except Exception as e:
                    commonStrings: CommonStrings = CommonStrings.getInstance()
                    logUtil: LogUtil = LogUtil.getInstance()
                    logUtil.put(commonStrings.EXCEPTION, self, commonStrings.RUN, e)
        # from javax.microedition.lcdui.Canvas import Canvas
        # from org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
        # from org.allbinary.logic.communication.log.LogUtil import LogUtil
        # from org.allbinary.string.CommonStrings import CommonStrings
        return locals()

    jr_module("org.allbinary.game.displayable.RepaintRunnable", _jdefine_RepaintRunnable)

