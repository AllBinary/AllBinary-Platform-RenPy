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
# package org.allbinary.media.graphics.geography.map

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.media.graphics.geography.map:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_GeographicMapCellTypeFactory():

        import math
        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from java.lang.JavaRuntimeStatic import java_fmax, java_fmin
        from java.lang.JavaRuntimeStatic import lazy_static


        class GeographicMapCellTypeFactory:
            instance: GeographicMapCellTypeFactory = None

            def _init_fields(self) -> None:
                from org.allbinary.logic.communication.log.LogUtil import LogUtil
                self.logUtil: LogUtil = LogUtil.getInstance()
                self.geographicMapCellTypeArray: list[GeographicMapCellType] = [None] * (512)

            def __init__(self) -> None:
                __class__._init_fields(self)


            @staticmethod
            def getInstance() -> GeographicMapCellTypeFactory:
                return GeographicMapCellTypeFactory.instance


            @staticmethod
            def getOrCreate(type_: int) -> GeographicMapCellType:
                registry: GeographicMapCellTypeFactory = GeographicMapCellTypeFactory.getInstance()
                return registry.resolveType(type_)


            def resolveType(self, type_: int) -> GeographicMapCellType:
                from org.allbinary.media.graphics.geography.map.GeographicMapCellType import GeographicMapCellType
                if type_ < 0:
                    raise ValueError("Negative geographic cell type")
                previous: list[GeographicMapCellType] = self.geographicMapCellTypeArray
                if type_ >= len(previous):
                    expanded: list[GeographicMapCellType] = [None] * (max(((((type_ + 1) + 0x80000000) & 0xFFFFFFFF) - 0x80000000), ((((len(previous) * 2) + 0x80000000) & 0xFFFFFFFF) - 0x80000000)))
                    __import__("java.lang.System", fromlist=["System"]).System.arraycopy(previous, 0, expanded, 0, len(previous))
                    self.geographicMapCellTypeArray = expanded
                if self.geographicMapCellTypeArray[type_] is None:
                    return GeographicMapCellType(type_, 0)
                return self.geographicMapCellTypeArray[type_]


            def get(self, type_: int) -> GeographicMapCellType:
                return self.geographicMapCellTypeArray[type_]


            def getGeographicMapCellTypeArray(self) -> list[GeographicMapCellType]:
                return self.geographicMapCellTypeArray


            def getStartType(self) -> int:
                raise RuntimeError()


            def getEndType(self) -> int:
                raise RuntimeError()


            def getEmptyType(self) -> int:
                raise RuntimeError()


            def isPath(self, cellType: GeographicMapCellType) -> bool:
                raise RuntimeError()
        # from org.allbinary.logic.communication.log.LogUtil import LogUtil


        def _GeographicMapCellTypeFactory_instance() -> object:
            return GeographicMapCellTypeFactory()

        lazy_static(GeographicMapCellTypeFactory, "instance", _GeographicMapCellTypeFactory_instance)
        return locals()

    jr_module("org.allbinary.media.graphics.geography.map.GeographicMapCellTypeFactory", _jdefine_GeographicMapCellTypeFactory)

