# 
# AllBinary Open License Version 1 
# Copyright (c) 2025 AllBinary 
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
# package org.allbinary.game.layer

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.game.layer:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_GeographicMapCellPositionAreaBase():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from java.lang.JavaRuntimeStatic import lazy_static
        from org.allbinary.game.layer.GeographicMapCellPositionAreaInterface import GeographicMapCellPositionAreaInterface


        class GeographicMapCellPositionAreaBase(GeographicMapCellPositionAreaInterface):
            NULL_GEOGRPAHIC_MAP_POSITION_AREA_BASE: GeographicMapCellPositionAreaBase = None


            def getNextSurroundingGeographicMapCellPosition(self) -> GeographicMapCellPosition:
                from org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
                raise RuntimeError()


            def getOccupyingGeographicMapCellPositionList(self) -> BasicArrayList:
                from org.allbinary.util.BasicArrayList import BasicArrayList
                raise RuntimeError()


            def getSurroundingGeographicMapCellPositionList(self) -> BasicArrayList:
                from org.allbinary.util.BasicArrayList import BasicArrayList
                raise RuntimeError()


            # throws Exception
            def update(self, geographicMapInterface: BasicGeographicMap) -> None:
                from org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
                raise RuntimeError()
        # from org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        # from org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        # from org.allbinary.util.BasicArrayList import BasicArrayList


        def _GeographicMapCellPositionAreaBase_NULL_GEOGRPAHIC_MAP_POSITION_AREA_BASE() -> object:
            return GeographicMapCellPositionAreaBase()

        lazy_static(GeographicMapCellPositionAreaBase, "NULL_GEOGRPAHIC_MAP_POSITION_AREA_BASE", _GeographicMapCellPositionAreaBase_NULL_GEOGRPAHIC_MAP_POSITION_AREA_BASE)
        return locals()

    jr_module("org.allbinary.game.layer.GeographicMapCellPositionAreaBase", _jdefine_GeographicMapCellPositionAreaBase)

