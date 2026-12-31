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
# package org.allbinary.math

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.math:
    from __future__ import annotations
    from allbinary_renpy import jr_module, jr_publish

    def _jdefine_AngleIncrementInfoFactory():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from java.lang.JavaRuntimeStatic import lazy_static


        class AngleIncrementInfoFactory:
            instance: AngleIncrementInfoFactory = None

            def _init_fields(self) -> None:
                self.angleIncrementInfo: list[AngleIncrementInfo] = [None] * (AngleFactory.getInstance().TOTAL_ANGLE)

            def __init__(self) -> None:
                __class__._init_fields(self)


            @staticmethod
            def getInstance() -> AngleIncrementInfoFactory:
                return AngleIncrementInfoFactory.instance


            def getAt(self, angleIncrement: int) -> AngleIncrementInfo:
                from org.allbinary.math.AngleIncrementInfo import AngleIncrementInfo
                halfAngleIncrement: int = (int(angleIncrement) >> (int(1) & 31))
                angleIncrementInfo: AngleIncrementInfo = None
                angleIncrementInfoCanBeNull: AngleIncrementInfo = self.angleIncrementInfo[halfAngleIncrement]
                if angleIncrementInfoCanBeNull is None:
                    angleIncrementInfo = AngleIncrementInfo(angleIncrement)
                    self.angleIncrementInfo[halfAngleIncrement] = angleIncrementInfo
                    return angleIncrementInfo
                else:
                    angleIncrementInfo = angleIncrementInfoCanBeNull
                return angleIncrementInfo
        jr_publish("org.allbinary.math.AngleIncrementInfoFactory", locals())
        from org.allbinary.math.AngleFactory import AngleFactory


        def _AngleIncrementInfoFactory_instance() -> object:
            return AngleIncrementInfoFactory()

        lazy_static(AngleIncrementInfoFactory, "instance", _AngleIncrementInfoFactory_instance)
        return locals()

    jr_module("org.allbinary.math.AngleIncrementInfoFactory", _jdefine_AngleIncrementInfoFactory)

