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
# package org.allbinary.game.layer

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.game.layer:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_AdvancedRTSPlayerLayerInterface():

        from java.lang.JavaRuntimeStatic import java_inherited_overloads
        from org.allbinary.game.layer.RTSPlayerLayerInterface import RTSPlayerLayerInterface


        # Java interface
        @java_inherited_overloads
        class AdvancedRTSPlayerLayerInterface(RTSPlayerLayerInterface):


            def getAdvancedPlayerOwnedRTSLayers(self) -> AdvancedPlayerOwnedRTSLayers:
                raise NotImplementedError()


            def isLocalPlayer(self) -> bool:
                raise NotImplementedError()


            def getGameType(self) -> GameType:
                from org.allbinary.game.GameType import GameType
                raise NotImplementedError()


            def getDecalBasicColor(self) -> BasicColor:
                from org.allbinary.graphics.color.BasicColor import BasicColor
                raise NotImplementedError()
        # from org.allbinary.game.GameType import GameType
        # from org.allbinary.graphics.color.BasicColor import BasicColor
        return locals()

    jr_module("org.allbinary.game.layer.AdvancedRTSPlayerLayerInterface", _jdefine_AdvancedRTSPlayerLayerInterface)

