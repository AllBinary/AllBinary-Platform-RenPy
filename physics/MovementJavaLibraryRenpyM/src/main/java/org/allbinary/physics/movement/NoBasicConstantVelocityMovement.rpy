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
# package org.allbinary.physics.movement

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.physics.movement:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_NoBasicConstantVelocityMovement():

        from java.lang.JavaRuntimeStatic import java_inherited_overloads
        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from org.allbinary.physics.movement.BasicConstantVelocityMovement import BasicConstantVelocityMovement


        @java_inherited_overloads
        class NoBasicConstantVelocityMovement(BasicConstantVelocityMovement):


            def __init__(self) -> None:
                from org.allbinary.game.physics.velocity.BasicVelocityProperties import BasicVelocityProperties
                from org.allbinary.logic.math.BasicDecimal import BasicDecimal
                super().__init__(BasicDecimal.ZERO_BIGDECIMAL, BasicVelocityProperties())


            # throws Exception
            def process(self, layer: AllBinaryGameLayer) -> None:
                from org.allbinary.game.layer.AllBinaryGameLayer import AllBinaryGameLayer
                pass
        # from org.allbinary.game.layer.AllBinaryGameLayer import AllBinaryGameLayer
        # from org.allbinary.game.physics.velocity.BasicVelocityProperties import BasicVelocityProperties
        # from org.allbinary.logic.math.BasicDecimal import BasicDecimal
        return locals()

    jr_module("org.allbinary.physics.movement.NoBasicConstantVelocityMovement", _jdefine_NoBasicConstantVelocityMovement)

