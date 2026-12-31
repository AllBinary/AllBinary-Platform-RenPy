#
# AllBinary Open License Version 1
# Copyright (c) 2011 AllBinary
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
# package org.allbinary.input.motion.button

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.input.motion.button:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_TouchButtonsBuilderFactory():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from java.lang.JavaRuntimeStatic import lazy_static


        class TouchButtonsBuilderFactory:
            NO_TOUCH_BUTTON_BUILDER_FACTORY: TouchButtonsBuilderFactory = None


            def getInstance(self) -> BaseTouchInput:
                from org.allbinary.input.motion.button.NoButtonsTouchInputFactory import NoButtonsTouchInputFactory
                return NoButtonsTouchInputFactory.getInstance()


        def _TouchButtonsBuilderFactory_NO_TOUCH_BUTTON_BUILDER_FACTORY() -> object:
            return TouchButtonsBuilderFactory()

        lazy_static(TouchButtonsBuilderFactory, "NO_TOUCH_BUTTON_BUILDER_FACTORY", _TouchButtonsBuilderFactory_NO_TOUCH_BUTTON_BUILDER_FACTORY)
        return locals()

    jr_module("org.allbinary.input.motion.button.TouchButtonsBuilderFactory", _jdefine_TouchButtonsBuilderFactory)

