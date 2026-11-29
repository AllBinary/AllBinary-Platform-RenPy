# Generated Code Do Not Modify
# package org.allbinary.media.graphics.geography.map.racetrack

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.media.graphics.geography.map.racetrack:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_AllBinaryTiledLayerFactoryInterface():



        # Java interface
        class AllBinaryTiledLayerFactoryInterface:


            # throws Exception
            def getInstance(self, raceTrackInfo: RaceTrackInfo, raceTrackData: RaceTrackData) -> AllBinaryTiledLayer:
                from org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
                raise NotImplementedError()


            # throws Exception
            def getMiniInstance(self, raceTrackData: RaceTrackData) -> AllBinaryTiledLayer:
                from org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
                raise NotImplementedError()
        # from org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
        return locals()

    jr_module("org.allbinary.media.graphics.geography.map.racetrack.AllBinaryTiledLayerFactoryInterface", _jdefine_AllBinaryTiledLayerFactoryInterface)

