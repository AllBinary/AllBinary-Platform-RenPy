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
# package org.allbinary.game.behavior.topview.placement

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.game.behavior.topview.placement:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_TileMapPlacementVisitor():



        class TileMapPlacementVisitor:


            def visit(self, lastMap: TiledMap, mapData: list[list[int]]) -> None:
                from org.mapeditor.core.TiledMap import TiledMap
                pass
        # from org.mapeditor.core.TiledMap import TiledMap
        return locals()

    jr_module("org.allbinary.game.behavior.topview.placement.TileMapPlacementVisitor", _jdefine_TileMapPlacementVisitor)

