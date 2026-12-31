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
# package org.allbinary.game.view

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.game.view:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_TileLayerPositionIntoViewPositionUtil():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


        class TileLayerPositionIntoViewPositionUtil:


            @staticmethod
            def init(gameCanvasInterface: AllBinaryGameCanvas, viewPosition: TileLayerPositionIntoViewPosition) -> None:
                from org.allbinary.game.view.TileLayerPositionIntoViewPosition import TileLayerPositionIntoViewPosition
                from org.allbinary.game.displayable.canvas.AllBinaryGameCanvas import AllBinaryGameCanvas
                from org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
                from org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
                from org.allbinary.media.graphics.geography.map.GeographicMapCompositeInterface import GeographicMapCompositeInterface
                geographicMapCompositeInterface: GeographicMapCompositeInterface = gameCanvasInterface.getLayerManager()
                geographicMapInterface: BasicGeographicMap = geographicMapCompositeInterface.getGeographicMapInterface()[0]
                tiledLayer: AllBinaryTiledLayer = geographicMapInterface.getAllBinaryTiledLayer()
                viewPosition.setTiledLayer(tiledLayer)
        # from org.allbinary.game.view.TileLayerPositionIntoViewPosition import TileLayerPositionIntoViewPosition
        # from org.allbinary.game.displayable.canvas.AllBinaryGameCanvas import AllBinaryGameCanvas
        # from org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
        # from org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        # from org.allbinary.media.graphics.geography.map.GeographicMapCompositeInterface import GeographicMapCompositeInterface
        return locals()

    jr_module("org.allbinary.game.view.TileLayerPositionIntoViewPositionUtil", _jdefine_TileLayerPositionIntoViewPositionUtil)

