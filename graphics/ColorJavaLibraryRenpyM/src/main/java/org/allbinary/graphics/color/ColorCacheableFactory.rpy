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

    def _jdefine_ColorCacheableFactory():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from org.allbinary.logic.util.cache.CacheableInterfaceFactoryInterface import CacheableInterfaceFactoryInterface


        class ColorCacheableFactory(CacheableInterfaceFactoryInterface):


            def __init__(self) -> None:
                pass


            def getInstance(self, key: object) -> CacheableInterface:
                from org.allbinary.graphics.color.ColorCacheable import ColorCacheable
                from org.allbinary.logic.util.cache.CacheableInterface import CacheableInterface
                return ColorCacheable(key)
        # from org.allbinary.logic.util.cache.CacheableInterface import CacheableInterface
        return locals()

    jr_module("org.allbinary.graphics.color.ColorCacheableFactory", _jdefine_ColorCacheableFactory)

