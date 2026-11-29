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
# package org.allbinary.logic.util.event

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.logic.util.event:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_AllBinaryEventCircularPool():

        from java.lang.JavaRuntimeStatic import java_inherited_overloads
        from org.allbinary.logic.util.cache.BaseCircularPool import BaseCircularPool


        @java_inherited_overloads
        class AllBinaryEventCircularPool(BaseCircularPool):


            def __init__(self, max: int) -> None:
                from org.allbinary.util.CircularIndexUtil import CircularIndexUtil
                super().__init__()
                self.OBJECT_ARRAY = [None] * (max)
                self.circularIndexUtil = CircularIndexUtil.createInstance(max)


            def initAllBinaryEventCircularPool(self, allBinaryEventObjectFactoryInterface: AllBinaryEventObjectFactoryInterface) -> None:
                self.circularIndexUtil.setIndex(0)
                size: int = self.circularIndexUtil.getSize()
                for index in range(0, size):
                    self.OBJECT_ARRAY[index] = allBinaryEventObjectFactoryInterface.getInstance()
        # from org.allbinary.util.CircularIndexUtil import CircularIndexUtil
        return locals()

    jr_module("org.allbinary.logic.util.event.AllBinaryEventCircularPool", _jdefine_AllBinaryEventCircularPool)

