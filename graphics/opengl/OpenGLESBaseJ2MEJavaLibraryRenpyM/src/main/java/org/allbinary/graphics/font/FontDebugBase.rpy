# Generated Code Do Not Modify
# package org.allbinary.graphics.font

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.graphics.font:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_FontDebugBase():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from java.lang.JavaRuntimeStatic import lazy_static


        #OpenGLESBaseJ2MEJavaLibrary
        class FontDebugBase:
            instanceBase: FontDebugBase = None

            def _init_fields(self) -> None:
                self.SET_FONT: str = "setFont"

            def __init__(self) -> None:
                __class__._init_fields(self)


            @staticmethod
            def getInstance() -> FontDebugBase:
                return FontDebugBase.instanceBase


            def debugMetrics(self, currentFont: Font, convertedTextSize: float, displayMetrics: object, stringBuffer: StringMaker) -> None:
                from javax.microedition.lcdui.Font import Font
                from org.allbinary.logic.string.StringMaker import StringMaker
                pass


            def debugDpi(self, densityDpi: int, stringBuffer: StringMaker) -> None:
                from org.allbinary.logic.string.StringMaker import StringMaker
                pass


            def debugDimension(self, currentFont: Font, convertedTextSize: float, longestDimensionTotalPixels: int, stringBuffer: StringMaker) -> None:
                from javax.microedition.lcdui.Font import Font
                from org.allbinary.logic.string.StringMaker import StringMaker
                pass
        # from javax.microedition.lcdui.Font import Font
        # from org.allbinary.logic.string.StringMaker import StringMaker


        def _FontDebugBase_instanceBase() -> object:
            return FontDebugBase()

        lazy_static(FontDebugBase, "instanceBase", _FontDebugBase_instanceBase)
        return locals()

    jr_module("org.allbinary.graphics.font.FontDebugBase", _jdefine_FontDebugBase)

