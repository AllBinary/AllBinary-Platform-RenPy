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
# package org.allbinary.graphics.color

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.graphics.color:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_ColorCompositeInterface():

        from java.lang.JavaRuntimeStatic import java_inherited_overloads
        from org.allbinary.graphics.color.BasicColorCompositeSetterInterface import BasicColorCompositeSetterInterface


        # Java interface
        @java_inherited_overloads
        class ColorCompositeInterface(BasicColorCompositeSetterInterface):


            def getBasicColorP(self) -> BasicColor:
                from jsinterop.annotations.JsMethod import JsMethod
                raise NotImplementedError()
        # from jsinterop.annotations.JsType import JsType
        # from jsinterop.annotations.JsMethod import JsMethod
        return locals()

    jr_module("org.allbinary.graphics.color.ColorCompositeInterface", _jdefine_ColorCompositeInterface)

