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
# package org.allbinary.animation.text

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.animation.text:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_CustomTextBox2():

        from java.lang.JavaRuntimeStatic import java_inherited_overloads
        from org.allbinary.graphics.form.item.CustomTextBox import CustomTextBox


        @java_inherited_overloads
        class CustomTextBox2(CustomTextBox):


            def __init__(self, cmdListener: CommandListener, label: str, text: str, maxSize: int, constraints: int, font: Font, backgroundBasicColor: BasicColor, foregroundBasicColor: BasicColor) -> None:
                from javax.microedition.lcdui.CommandListener import CommandListener
                from javax.microedition.lcdui.Font import Font
                from org.allbinary.graphics.color.BasicColor import BasicColor
                super().__init__(cmdListener, label, text, maxSize, constraints, font, backgroundBasicColor, foregroundBasicColor)
                self.getTextFieldItem().setFocus(True)
        # from javax.microedition.lcdui.CommandListener import CommandListener
        # from javax.microedition.lcdui.Font import Font
        # from org.allbinary.graphics.color.BasicColor import BasicColor
        return locals()

    jr_module("org.allbinary.animation.text.CustomTextBox2", _jdefine_CustomTextBox2)

