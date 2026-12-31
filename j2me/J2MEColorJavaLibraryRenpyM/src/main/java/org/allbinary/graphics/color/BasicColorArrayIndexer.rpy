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

    def _jdefine_BasicColorArrayIndexer():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


        class BasicColorArrayIndexer:

            def _init_fields(self) -> None:
                if "basicColorArray" not in vars(self): self.basicColorArray: list[BasicColor] = None
                if "circularIndexUtil" not in vars(self): self.circularIndexUtil: CircularIndexUtil = None


            def __init__(self, basicColorArray: list[BasicColor]) -> None:
                from org.allbinary.util.CircularIndexUtil import CircularIndexUtil
                from jsinterop.annotations.JsConstructor import JsConstructor
                __class__._init_fields(self)
                self.basicColorArray = basicColorArray
                self.circularIndexUtil = CircularIndexUtil.createInstance(len(self.basicColorArray))


            def next(self) -> None:
                from jsinterop.annotations.JsMethod import JsMethod
                self.circularIndexUtil.next()


            def get(self) -> BasicColor:
                from jsinterop.annotations.JsMethod import JsMethod
                return self.basicColorArray[self.circularIndexUtil.getIndex()]


            def getBasicColorArray(self) -> list[BasicColor]:
                from jsinterop.annotations.JsMethod import JsMethod
                return self.basicColorArray
        # from jsinterop.annotations.JsType import JsType
        # from org.allbinary.util.CircularIndexUtil import CircularIndexUtil
        # from jsinterop.annotations.JsMethod import JsMethod
        # from jsinterop.annotations.JsConstructor import JsConstructor
        return locals()

    jr_module("org.allbinary.graphics.color.BasicColorArrayIndexer", _jdefine_BasicColorArrayIndexer)

