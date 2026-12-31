# Generated Code Do Not Modify
# package org.allbinary.animation

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.animation:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_NullRotationAnimation():

        from java.lang.JavaRuntimeStatic import java_inherited_overloads
        from java.lang.JavaRuntimeStatic import java_divide
        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from org.allbinary.animation.RotationAnimation import RotationAnimation


        @java_inherited_overloads
        class NullRotationAnimation(RotationAnimation):


            @staticmethod
            def createTotalAngle(angleInfo: AngleInfo, totalAngle: int, animationBehavior: AnimationBehavior) -> NullRotationAnimation:
                from org.allbinary.math.AngleInfo import AngleInfo
                from org.allbinary.util.CircularIndexUtil import CircularIndexUtil
                return NullRotationAnimation(angleInfo, CircularIndexUtil.createInstance(java_divide(totalAngle, angleInfo.getAngleIncrementInfo().getAngleIncrement())), animationBehavior)


            @staticmethod
            def createQuarter(animationBehavior: AnimationBehavior) -> NullRotationAnimation:
                from org.allbinary.math.AngleFactory import AngleFactory
                from org.allbinary.math.AngleInfo import AngleInfo
                from org.allbinary.util.CircularIndexUtil import CircularIndexUtil
                return NullRotationAnimation(AngleInfo.getInstance(AngleFactory.getInstance().QUARTER_TOTAL_ANGLE), CircularIndexUtil.createInstance(4), animationBehavior)


            def __init__(self, angleInfo: AngleInfo, circularIndexUtil: CircularIndexUtil, animationBehavior: AnimationBehavior) -> None:
                from org.allbinary.math.AngleInfo import AngleInfo
                from org.allbinary.util.CircularIndexUtil import CircularIndexUtil
                super().__init__(angleInfo, circularIndexUtil, animationBehavior)


            # throws Exception
            def getAnimationSize(self) -> int:
                return 0
        # from org.allbinary.math.AngleFactory import AngleFactory
        # from org.allbinary.math.AngleInfo import AngleInfo
        # from org.allbinary.util.CircularIndexUtil import CircularIndexUtil
        return locals()

    jr_module("org.allbinary.animation.NullRotationAnimation", _jdefine_NullRotationAnimation)

