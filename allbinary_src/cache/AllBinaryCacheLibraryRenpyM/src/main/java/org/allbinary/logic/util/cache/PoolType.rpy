# 
# AllBinary Open License Version 1 
# Copyright (c) 2007 AllBinary 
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

    def _jdefine_PoolType():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string


        class PoolType:

            def _init_fields(self) -> None:
                if "cacheType" not in vars(self): self.cacheType: CacheType = None


            def __init__(self, cacheType: CacheType) -> None:
                __class__._init_fields(self)
                self.cacheType = cacheType


            def getCacheType(self) -> CacheType:
                return self.cacheType


            def toString(self) -> str:
                POOL_TYPE: str = "PoolType: "
                return (POOL_TYPE if POOL_TYPE is not None else "null") + (_js if (_js := str(self.getCacheType())) is not None else "null")

            def __str__(self) -> str:
                return self.toString()
        return locals()

    jr_module("org.allbinary.logic.util.cache.PoolType", _jdefine_PoolType)

