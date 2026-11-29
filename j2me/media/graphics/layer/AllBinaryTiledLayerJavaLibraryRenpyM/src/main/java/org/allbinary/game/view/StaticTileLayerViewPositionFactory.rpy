# 
# AllBinary Open License Version 1 
# Copyright (c) 2006 AllBinary 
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

    def _jdefine_StaticTileLayerViewPositionFactory():

        from org.allbinary.view.ViewPositionFactoryInterface import ViewPositionFactoryInterface


        class StaticTileLayerViewPositionFactory(ViewPositionFactoryInterface):


            # throws Exception
            def getInstance(self) -> ViewPositionBase:
                from org.allbinary.game.view.StaticTileLayerIntoPositionViewPosition import StaticTileLayerIntoPositionViewPosition
                from org.allbinary.view.ViewPositionBase import ViewPositionBase
                return StaticTileLayerIntoPositionViewPosition()
        # from org.allbinary.view.ViewPositionBase import ViewPositionBase
        return locals()

    jr_module("org.allbinary.game.view.StaticTileLayerViewPositionFactory", _jdefine_StaticTileLayerViewPositionFactory)

