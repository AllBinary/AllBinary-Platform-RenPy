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
# package org.allbinary.media.graphics.geography.pathfinding

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.media.graphics.geography.pathfinding:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_PathFindingNodeCostInfoFactoryBaseInterface():



        # Java interface
        class PathFindingNodeCostInfoFactoryBaseInterface:


            # throws Exception
            def create(self, geographicMapInterface: BasicGeographicMap, comingFromGeographicMapCellPosition: GeographicMapCellPosition, geographicMapCellPosition: GeographicMapCellPosition, costFromStart: int, costToEnd: int) -> None:
                from org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
                from org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
                raise NotImplementedError()


            # throws Exception
            def getTotalCost(self, geographicMapInterface: BasicGeographicMap, comingFromGeographicMapCellPosition: GeographicMapCellPosition, geographicMapCellPosition: GeographicMapCellPosition) -> int:
                from org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
                from org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
                raise NotImplementedError()
        # from org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        # from org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        return locals()

    jr_module("org.allbinary.media.graphics.geography.pathfinding.PathFindingNodeCostInfoFactoryBaseInterface", _jdefine_PathFindingNodeCostInfoFactoryBaseInterface)

