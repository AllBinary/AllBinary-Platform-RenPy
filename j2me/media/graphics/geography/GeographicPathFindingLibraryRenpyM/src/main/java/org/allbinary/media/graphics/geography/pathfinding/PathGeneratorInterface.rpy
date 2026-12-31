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
# package org.allbinary.media.graphics.geography.pathfinding

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.media.graphics.geography.pathfinding:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_PathGeneratorInterface():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


        # Java interface
        class PathGeneratorInterface:


            # throws Exception
            def createList(self, geographicMapInterface: BasicGeographicMap, geographicMapCellHistory: GeographicMapCellHistory, pathFindingInfo: PathFindingInfo, totalPaths: int) -> BasicArrayList:
                from org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
                from org.allbinary.media.graphics.geography.map.GeographicMapCellHistory import GeographicMapCellHistory
                from org.allbinary.util.BasicArrayList import BasicArrayList
                raise NotImplementedError()
        # from org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        # from org.allbinary.media.graphics.geography.map.GeographicMapCellHistory import GeographicMapCellHistory
        # from org.allbinary.util.BasicArrayList import BasicArrayList
        return locals()

    jr_module("org.allbinary.media.graphics.geography.pathfinding.PathGeneratorInterface", _jdefine_PathGeneratorInterface)

