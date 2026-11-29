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
# package org.allbinary.game.collision

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.game.collision:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_CollidableBaseBehaviorFactory():

        from org.allbinary.game.collision.CollidableBaseBehaviorFactoryInterface import CollidableBaseBehaviorFactoryInterface


        class CollidableBaseBehaviorFactory(CollidableBaseBehaviorFactoryInterface):


            def createBehavior(self) -> CollidableBaseBehavior:
                raise RuntimeError()
        return locals()

    jr_module("org.allbinary.game.collision.CollidableBaseBehaviorFactory", _jdefine_CollidableBaseBehaviorFactory)

