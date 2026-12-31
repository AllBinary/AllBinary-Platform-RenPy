# 
# AllBinary Open License Version 1 
# Copyright (c) 2022 AllBinary 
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
# package org.allbinary.game.behavior.topview

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.game.behavior.topview:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_TopViewCharacterBehavior():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


        class TopViewCharacterBehavior:


            # throws Exception
            def terrainEvent(self, layer: AllBinaryLayer, direction: Direction, x: int, y: int, geographicMapInterfaceArray: list[BasicGeographicMap], geographicMapCellPosition: GeographicMapCellPosition) -> None:
                from org.allbinary.direction.Direction import Direction
                from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
                from org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
                from org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
                pass


            def terrainMove(self, layer: AllBinaryLayer, geographicMapInterfaceArray: list[BasicGeographicMap], x: int, y: int) -> None:
                from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
                from org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
                pass


            def hasSolidBlock(self, geographicMapInterfaceArray: list[BasicGeographicMap], geographicMapCellTypeArray: list[GeographicMapCellType]) -> bool:
                from org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
                from org.allbinary.media.graphics.geography.map.GeographicMapCellType import GeographicMapCellType
                from org.allbinary.media.graphics.geography.map.topview.BasicTopViewGeographicMapCellTypeFactory import BasicTopViewGeographicMapCellTypeFactory
                size: int = len(geographicMapInterfaceArray)
                basicTopViewGeographicMapCellTypeFactory: BasicTopViewGeographicMapCellTypeFactory = None
                for index in range(0, size):
                    basicTopViewGeographicMapCellTypeFactory = geographicMapInterfaceArray[index].getGeographicMapCellTypeFactory()
                    if basicTopViewGeographicMapCellTypeFactory.BLOCK_CELL_TYPE.isType(geographicMapCellTypeArray[index]):
                        return True
                return False
        # from org.allbinary.direction.Direction import Direction
        # from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        # from org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        # from org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        # from org.allbinary.media.graphics.geography.map.GeographicMapCellType import GeographicMapCellType
        # from org.allbinary.media.graphics.geography.map.topview.BasicTopViewGeographicMapCellTypeFactory import BasicTopViewGeographicMapCellTypeFactory
        return locals()

    jr_module("org.allbinary.game.behavior.topview.TopViewCharacterBehavior", _jdefine_TopViewCharacterBehavior)

