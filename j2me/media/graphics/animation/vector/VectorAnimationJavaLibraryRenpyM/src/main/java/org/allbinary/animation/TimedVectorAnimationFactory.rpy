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
# package org.allbinary.animation

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.animation:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_TimedVectorAnimationFactory():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from org.allbinary.animation.VectorAnimationFactoryInterface import VectorAnimationFactoryInterface


        class TimedVectorAnimationFactory(VectorAnimationFactoryInterface):


            def getInstance(self, points: list[list[list[int]]], basicColor: BasicColor) -> VectorAnimation:
                from org.allbinary.animation.TimedVectorAnimation import TimedVectorAnimation
                from org.allbinary.animation.AnimationBehavior import AnimationBehavior
                from org.allbinary.graphics.color.BasicColor import BasicColor
                return TimedVectorAnimation(points, basicColor, AnimationBehavior.getInstance())
        # from org.allbinary.graphics.color.BasicColor import BasicColor
        return locals()

    jr_module("org.allbinary.animation.TimedVectorAnimationFactory", _jdefine_TimedVectorAnimationFactory)

