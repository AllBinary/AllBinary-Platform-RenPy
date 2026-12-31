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

    def _jdefine_SingletonAnimationInterfaceFactory():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from java.lang.JavaRuntimeStatic import java_bases
        from org.allbinary.animation.AnimationInterfaceFactoryInterface import AnimationInterfaceFactoryInterface
        from org.allbinary.animation.ProceduralAnimationInterfaceFactoryInterface import ProceduralAnimationInterfaceFactoryInterface


        class SingletonAnimationInterfaceFactory(*java_bases(AnimationInterfaceFactoryInterface, ProceduralAnimationInterfaceFactoryInterface)):

            def _init_fields(self) -> None:
                if "animationInterface" not in vars(self): self.animationInterface: Animation = None


            def __init__(self, animationInterface: Animation) -> None:
                __class__._init_fields(self)
                self.animationInterface = animationInterface


            # throws Exception
            def getInstance(self, instanceId: int) -> Animation:
                return self.animationInterface


            # throws Exception
            def getInstanceAnimation(self, animationInterface: Animation) -> Animation:
                return self.animationInterface


            def setInitialScale(self, scaleProperties: ScaleProperties) -> None:
                from org.allbinary.media.ScaleProperties import ScaleProperties
                pass
        # from org.allbinary.media.ScaleProperties import ScaleProperties
        return locals()

    jr_module("org.allbinary.animation.SingletonAnimationInterfaceFactory", _jdefine_SingletonAnimationInterfaceFactory)

