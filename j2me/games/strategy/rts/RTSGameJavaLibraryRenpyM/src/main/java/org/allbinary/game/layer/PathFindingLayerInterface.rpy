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
# package org.allbinary.game.layer

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.game.layer:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_PathFindingLayerInterface():

        from java.lang.JavaRuntimeStatic import java_inherited_overloads
        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from java.lang.JavaRuntimeStatic import java_bases
        from org.allbinary.game.combat.destroy.DestroyableInterface import DestroyableInterface
        from org.allbinary.game.identification.GroupInterfaceCompositeInterface import GroupInterfaceCompositeInterface
        from org.allbinary.game.input.GameKeyEventSourceInterface import GameKeyEventSourceInterface
        from org.allbinary.game.layer.waypoint.WaypointLayerInterface import WaypointLayerInterface


        # Java interface
        @java_inherited_overloads
        class PathFindingLayerInterface(*java_bases(WaypointLayerInterface, GameKeyEventSourceInterface, GroupInterfaceCompositeInterface, DestroyableInterface)):


            # throws Exception
            def getEndGeographicMapCellPositionList(self) -> BasicArrayList:
                from org.allbinary.util.BasicArrayList import BasicArrayList
                raise NotImplementedError()


            def shouldHandleStartSameAsEnd(self) -> bool:
                raise NotImplementedError()


            def getGeographicMapCellPositionArea(self) -> GeographicMapCellPositionAreaBase:
                raise NotImplementedError()


            def getHudPaintable(self) -> SelectionHudPaintable:
                raise NotImplementedError()


            # throws Exception
            def handleCost(self, ownerLayer: PathFindingLayerInterface) -> None:
                raise NotImplementedError()


            def getParentLayer(self) -> PathFindingLayerInterface:
                raise NotImplementedError()


            def getRTSLayer2LogHelper(self) -> RTSLayer2LogHelper:
                raise NotImplementedError()


            # throws Exception
            def setTarget(self, targetGameLayer: PathFindingLayerInterface) -> None:
                raise NotImplementedError()
        # from org.allbinary.util.BasicArrayList import BasicArrayList
        return locals()

    jr_module("org.allbinary.game.layer.PathFindingLayerInterface", _jdefine_PathFindingLayerInterface)

