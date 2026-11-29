# 
# AllBinary Open License Version 1 
# Copyright (c) 2025 AllBinary 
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

    def _jdefine_SpriteFactoryInterface():



        # Java interface
        class SpriteFactoryInterface:


            def createSprite(self, image: Image, frameWidth: int, frameHeight: int) -> Sprite:
                from javax.microedition.lcdui.Image import Image
                from javax.microedition.lcdui.game.Sprite import Sprite
                raise NotImplementedError()
        # from javax.microedition.lcdui.Image import Image
        # from javax.microedition.lcdui.game.Sprite import Sprite
        return locals()

    jr_module("org.allbinary.game.layer.SpriteFactoryInterface", _jdefine_SpriteFactoryInterface)

