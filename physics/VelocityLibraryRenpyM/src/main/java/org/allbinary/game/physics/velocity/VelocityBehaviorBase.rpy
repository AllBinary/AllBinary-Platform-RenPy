# 
# AllBinary Open License Version 1 
# Copyright (c) 2022 AllBinary 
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
# package org.allbinary.game.physics.velocity

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.game.physics.velocity:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_VelocityBehaviorBase():



        class VelocityBehaviorBase:


            def reduce(self, velocityProperties: BasicVelocityProperties, nominator: int, denominator: int) -> None:
                pass


            def reduceX(self, velocityProperties: BasicVelocityProperties, nominator: int, denominator: int) -> None:
                pass


            def reduceY(self, velocityProperties: BasicVelocityProperties, nominator: int, denominator: int) -> None:
                pass
        return locals()

    jr_module("org.allbinary.game.physics.velocity.VelocityBehaviorBase", _jdefine_VelocityBehaviorBase)

