# 
# AllBinary Open License Version 1 
# Copyright (c) 2003 AllBinary 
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

    def _jdefine_PlayerOwnedRTSLayers():



        class PlayerOwnedRTSLayers:

            def _init_fields(self) -> None:
                from org.allbinary.util.BasicArrayListD import BasicArrayListD
                self.rtsLayerList: BasicArrayList = BasicArrayListD()

            def __init__(self) -> None:
                __class__._init_fields(self)


            def toString(self) -> str:
                from org.allbinary.logic.string.StringMaker import StringMaker
                stringBuffer: StringMaker = StringMaker()
                stringBuffer.append("All: ")
                stringBuffer.appendint(self.rtsLayerList.size())
                return str(stringBuffer)

            def __str__(self) -> str:
                return self.toString()
        # from org.allbinary.logic.string.StringMaker import StringMaker
        # from org.allbinary.util.BasicArrayList import BasicArrayList
        # from org.allbinary.util.BasicArrayListD import BasicArrayListD
        return locals()

    jr_module("org.allbinary.game.layer.PlayerOwnedRTSLayers", _jdefine_PlayerOwnedRTSLayers)

