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
# package org.allbinary.logic.util.cache

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.logic.util.cache:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_ImageCacheable():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


        class ImageCacheable:

            def _init_fields(self) -> None:
                from org.allbinary.logic.string.StringUtil import StringUtil
                self.name: str = StringUtil.getInstance().EMPTY_STRING


            def __init__(self, name: str, anyType: object) -> None:
                __class__._init_fields(self)


            def getKey(self) -> object:
                return self.name


            def toString(self) -> str:
                return self.name

            def __str__(self) -> str:
                return self.toString()
        # from org.allbinary.logic.string.StringUtil import StringUtil
        return locals()

    jr_module("org.allbinary.logic.util.cache.ImageCacheable", _jdefine_ImageCacheable)

