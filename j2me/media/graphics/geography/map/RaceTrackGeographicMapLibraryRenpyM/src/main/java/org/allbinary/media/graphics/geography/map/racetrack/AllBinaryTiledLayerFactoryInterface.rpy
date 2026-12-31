# Generated Code Do Not Modify
# package org.allbinary.media.graphics.geography.map.racetrack

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.media.graphics.geography.map.racetrack:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_AllBinaryTiledLayerFactoryInterface():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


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

