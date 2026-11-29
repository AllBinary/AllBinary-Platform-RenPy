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

    def _jdefine_AutomaticCacheInterface():

        from java.lang.JavaRuntimeStatic import java_inherited_overloads
        from org.allbinary.logic.util.cache.CacheInterface import CacheInterface


        # Java interface
        @java_inherited_overloads
        class AutomaticCacheInterface(CacheInterface):


            # throws Exception
            def get(self, key: object) -> CacheableInterface:
                raise NotImplementedError()
        return locals()

    jr_module("org.allbinary.logic.util.cache.AutomaticCacheInterface", _jdefine_AutomaticCacheInterface)

