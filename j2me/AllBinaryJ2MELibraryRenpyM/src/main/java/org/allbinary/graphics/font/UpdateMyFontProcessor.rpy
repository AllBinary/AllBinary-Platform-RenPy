# 
# AllBinary Open License Version 1 
# Copyright (c) 2025 AllBinary 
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
# package org.allbinary.graphics.font

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.graphics.font:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_UpdateMyFontProcessor():

        from java.lang.JavaRuntimeStatic import java_inherited_overloads
        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from org.allbinary.graphics.font.MyFontProcessor import MyFontProcessor


        @java_inherited_overloads
        class UpdateMyFontProcessor(MyFontProcessor):
            def _java_defaults(self):
                vars(self).setdefault("updateMeasurementProcessor", None)

            def _init_fields(self) -> None:
                if "updateMeasurementProcessor" not in vars(self): self.updateMeasurementProcessor: UpdateMyFontInterface = None


            def __init__(self, keyValueDrawCharArray: UpdateMyFontInterface) -> None:
                __class__._java_defaults(self)
                super().__init__()
                __class__._init_fields(self)
                self.updateMeasurementProcessor = keyValueDrawCharArray


            def process(self, graphics: Graphics) -> None:
                from javax.microedition.lcdui.Graphics import Graphics
                self.updateMeasurementProcessor.updateMeasurement(graphics)
        # from javax.microedition.lcdui.Graphics import Graphics
        return locals()

    jr_module("org.allbinary.graphics.font.UpdateMyFontProcessor", _jdefine_UpdateMyFontProcessor)

