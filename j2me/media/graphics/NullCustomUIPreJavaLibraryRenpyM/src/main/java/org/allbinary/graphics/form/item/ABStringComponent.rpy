# Generated Code Do Not Modify
# package org.allbinary.graphics.form.item

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.graphics.form.item:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_ABStringComponent():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from java.lang.JavaRuntimeStatic import lazy_static


        class ABStringComponent:
            NULL_STRING_COMPONENT: ABStringComponent = None


            def getBackgroundBasicColor(self) -> BasicColor:
                from org.allbinary.graphics.color.BasicColor import BasicColor
                from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
                return BasicColorFactory.getInstance().WHITE


            def __init__(self, backgroundBasicColor: BasicColor, foregroundBasicColor: BasicColor) -> None:
                from org.allbinary.graphics.color.BasicColor import BasicColor
                pass


            def getForegroundBasicColor(self) -> BasicColor:
                from org.allbinary.graphics.color.BasicColor import BasicColor
                from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
                return BasicColorFactory.getInstance().WHITE


            def setForegroundBasicColor(self, foregroundBasicColor: BasicColor) -> None:
                from org.allbinary.graphics.color.BasicColor import BasicColor
                pass
        # from org.allbinary.graphics.color.BasicColor import BasicColor
        # from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory


        def _ABStringComponent_NULL_STRING_COMPONENT() -> object:
            from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
            return ABStringComponent(BasicColorFactory.getInstance().BLACK, BasicColorFactory.getInstance().WHITE)

        lazy_static(ABStringComponent, "NULL_STRING_COMPONENT", _ABStringComponent_NULL_STRING_COMPONENT)
        return locals()

    jr_module("org.allbinary.graphics.form.item.ABStringComponent", _jdefine_ABStringComponent)

