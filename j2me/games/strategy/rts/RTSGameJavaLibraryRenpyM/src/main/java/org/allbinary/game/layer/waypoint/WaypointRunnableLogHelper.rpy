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
# package org.allbinary.game.layer.waypoint

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.game.layer.waypoint:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_WaypointRunnableLogHelper():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from java.lang.JavaRuntimeStatic import lazy_static


        class WaypointRunnableLogHelper:
            instance: WaypointRunnableLogHelper = None


            @staticmethod
            def getInstance() -> WaypointRunnableLogHelper:
                return WaypointRunnableLogHelper.instance


            def start(self, pathFindingLayerInterface: PathFindingLayerInterface) -> None:
                from org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
                pass


            def end(self, pathFindingLayerInterface: PathFindingLayerInterface) -> None:
                from org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
                pass
        # from org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface


        def _WaypointRunnableLogHelper_instance() -> object:
            return WaypointRunnableLogHelper()

        lazy_static(WaypointRunnableLogHelper, "instance", _WaypointRunnableLogHelper_instance)
        return locals()

    jr_module("org.allbinary.game.layer.waypoint.WaypointRunnableLogHelper", _jdefine_WaypointRunnableLogHelper)

