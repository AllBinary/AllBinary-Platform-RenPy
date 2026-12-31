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
# package org.allbinary.game.collision

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.game.collision:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_CollidableHelperFactory():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


        class CollidableHelperFactory:


            @staticmethod
            def getInstance() -> CollisionHelper:
                from org.allbinary.game.collision.SourceCollisionHelper import SourceCollisionHelper
                from org.allbinary.game.collision.CollisionHelper import CollisionHelper
                from org.allbinary.game.configuration.feature.Features import Features
                from org.allbinary.game.configuration.feature.GameFeatureFactory import GameFeatureFactory
                from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
                if Features.getInstance().isFeature(GameFeatureFactory.getInstance().COLLISIONS_WITH_SOURCE):
                    return CollisionHelper(AllBinaryLayer.NULL_ALLBINARY_LAYER)
                else:
                    return SourceCollisionHelper(AllBinaryLayer.NULL_ALLBINARY_LAYER)
        # from org.allbinary.game.configuration.feature.Features import Features
        # from org.allbinary.game.configuration.feature.GameFeatureFactory import GameFeatureFactory
        # from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        return locals()

    jr_module("org.allbinary.game.collision.CollidableHelperFactory", _jdefine_CollidableHelperFactory)

