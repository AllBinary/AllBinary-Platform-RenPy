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

    def _jdefine_BaseCircularPool():

        from java.lang.JavaMonitor import java_monitor, java_wait
        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        import threading


        class BaseCircularPool:
            _lock = threading.RLock()

            def _init_fields(self) -> None:
                from org.allbinary.logic.NullUtil import NullUtil
                from org.allbinary.util.CircularIndexUtil import CircularIndexUtil
                self.lockObject: object = object()
                self.circularIndexUtil: CircularIndexUtil = CircularIndexUtil.NULL_CIRCULAR_INDEX_UTIL
                self.OBJECT_ARRAY: list[object] = NullUtil.getInstance().NULL_OBJECT_ARRAY

            def __init__(self) -> None:
                __class__._init_fields(self)


            # throws Exception
            def getNextInstance(self) -> object:
                from jsinterop.annotations.JsMethod import JsMethod
                with java_monitor(self.lockObject):
                    anyType: object = self.OBJECT_ARRAY[self.circularIndexUtil.getIndex()]
                    self.circularIndexUtil.next()
                    return anyType


            def init(self, allBinaryObjectFactoryInterface: AllBinaryObjectFactoryInterface) -> None:
                from jsinterop.annotations.JsMethod import JsMethod
                self.circularIndexUtil.setIndex(0)
                size: int = self.circularIndexUtil.getSize()
                for index in range(0, size):
                    self.OBJECT_ARRAY.__setitem__(index, allBinaryObjectFactoryInterface.getInstance())


            # throws Exception
            def getInstance(self, index: int) -> object:
                from jsinterop.annotations.JsMethod import JsMethod
                return self.OBJECT_ARRAY[index]
        # from jsinterop.annotations.JsType import JsType
        # from org.allbinary.logic.NullUtil import NullUtil
        # from org.allbinary.util.CircularIndexUtil import CircularIndexUtil
        # from jsinterop.annotations.JsMethod import JsMethod
        # from jsinterop.annotations.JsProperty import JsProperty
        return locals()

    jr_module("org.allbinary.logic.util.cache.BaseCircularPool", _jdefine_BaseCircularPool)

