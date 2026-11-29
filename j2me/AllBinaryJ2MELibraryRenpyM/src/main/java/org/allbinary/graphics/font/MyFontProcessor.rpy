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

    def _jdefine_MyFontProcessor():

        from java.lang.JavaRuntimeStatic import lazy_static


        class MyFontProcessor:
            instance: MyFontProcessor = None


            @staticmethod
            def defaultCharWidth(font: Font) -> int:
                from javax.microedition.lcdui.Font import Font
                return font.charWidth('C')


            @staticmethod
            def defaultStringWidth(font: Font, size: int) -> int:
                from javax.microedition.lcdui.Font import Font
                return MyFontProcessor.defaultCharWidth(font) * size


            @staticmethod
            def getInstance() -> MyFontProcessor:
                return MyFontProcessor.instance


            def process(self, graphics: Graphics) -> None:
                from javax.microedition.lcdui.Graphics import Graphics
                pass
        # from javax.microedition.lcdui.Font import Font
        # from javax.microedition.lcdui.Graphics import Graphics


        def _MyFontProcessor_instance() -> object:
            return MyFontProcessor()

        lazy_static(MyFontProcessor, "instance", _MyFontProcessor_instance)
        return locals()

    jr_module("org.allbinary.graphics.font.MyFontProcessor", _jdefine_MyFontProcessor)

