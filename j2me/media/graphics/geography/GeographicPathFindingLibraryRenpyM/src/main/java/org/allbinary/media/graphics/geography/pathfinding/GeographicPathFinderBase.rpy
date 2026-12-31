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

    def _jdefine_GeographicPathFinderBase():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from java.lang.JavaRuntimeStatic import lazy_static


        class GeographicPathFinderBase:
            NULL_GEOGRAPHIC_PATH_FINDER_BASE: GeographicPathFinderBase = None

            def _init_fields(self) -> None:
                from org.allbinary.string.CommonStrings import CommonStrings
                self.commonStrings: CommonStrings = CommonStrings.getInstance()

            def __init__(self) -> None:
                __class__._init_fields(self)


            # throws Exception
            def searchTotalPath(self, startPathFindingNodeList: BasicArrayList, endPathFindingNodeList: BasicArrayList, totalPaths: int) -> BasicArrayList:
                from org.allbinary.util.BasicArrayList import BasicArrayList
                raise RuntimeError()


            # throws Exception
            def searchTotalPathN(self, startPathFindingNodeList: BasicArrayList, endPathFindingNodeList: BasicArrayList, totalPaths: int, multipassState: MultipassState) -> BasicArrayList:
                from org.allbinary.util.BasicArrayList import BasicArrayList
                raise RuntimeError()
        # from org.allbinary.string.CommonStrings import CommonStrings
        # from org.allbinary.util.BasicArrayList import BasicArrayList


        def _GeographicPathFinderBase_NULL_GEOGRAPHIC_PATH_FINDER_BASE() -> object:
            return GeographicPathFinderBase()

        lazy_static(GeographicPathFinderBase, "NULL_GEOGRAPHIC_PATH_FINDER_BASE", _GeographicPathFinderBase_NULL_GEOGRAPHIC_PATH_FINDER_BASE)
        return locals()

    jr_module("org.allbinary.media.graphics.geography.pathfinding.GeographicPathFinderBase", _jdefine_GeographicPathFinderBase)

