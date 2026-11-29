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
# package org.allbinary.game.ag.layer.pickup.life

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.game.ag.layer.pickup.life:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_LifeLayerFactory():

        from org.allbinary.layer.AllBinaryLayerFactoryInterface import AllBinaryLayerFactoryInterface


        class LifeLayerFactory(AllBinaryLayerFactoryInterface):


            # throws Exception
            def getInstance(self) -> AllBinaryLayer:
                from org.allbinary.game.ag.layer.pickup.life.LifeLayer import LifeLayer
                from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
                return LifeLayer()
        # from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        return locals()

    jr_module("org.allbinary.game.ag.layer.pickup.life.LifeLayerFactory", _jdefine_LifeLayerFactory)

