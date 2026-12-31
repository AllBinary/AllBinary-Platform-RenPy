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
# package org.allbinary.game.health

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.game.health:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_HealthBarAnimationInterfaceFactory():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from java.lang.JavaRuntimeStatic import java_bases
        from org.allbinary.animation.AnimationInterfaceFactoryInterface import AnimationInterfaceFactoryInterface
        from org.allbinary.animation.ProceduralAnimationInterfaceFactoryInterface import ProceduralAnimationInterfaceFactoryInterface


        class HealthBarAnimationInterfaceFactory(*java_bases(AnimationInterfaceFactoryInterface, ProceduralAnimationInterfaceFactoryInterface)):


            def __init__(self) -> None:
                pass


            # throws Exception
            def getInstanceByLocation(self, layerInterface: AllBinaryLayer, location: int) -> HealthBarAnimation:
                from org.allbinary.game.health.HealthBarThreedAnimation import HealthBarThreedAnimation
                from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
                return HealthBarThreedAnimation(layerInterface, location)


            # throws Exception
            def getInstance(self, instanceId: int) -> Animation:
                from org.allbinary.animation.Animation import Animation
                return None


            # throws Exception
            def getInstanceAnimation(self, animationInterface: Animation) -> Animation:
                from org.allbinary.animation.Animation import Animation
                return None


            def setInitialScale(self, scaleProperties: ScaleProperties) -> None:
                from org.allbinary.media.ScaleProperties import ScaleProperties
                pass
        # from org.allbinary.animation.Animation import Animation
        # from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        # from org.allbinary.media.ScaleProperties import ScaleProperties
        return locals()

    jr_module("org.allbinary.game.health.HealthBarAnimationInterfaceFactory", _jdefine_HealthBarAnimationInterfaceFactory)

