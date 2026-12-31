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
# package org.allbinary.input.automation

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.input.automation:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_PointFactory():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        # from java.awt.Point import Point


        class PointFactory:
            pointArray: list[list[Point]] = [[None] * (3000) for _ in range(3000)]


            def __init__(self) -> None:
                pass


            @staticmethod
            def getInstance(x: int, y: int) -> Point:
                point: Point = PointFactory.pointArray[x][y]
                if point is None:
                    point = ((_ja1 := PointFactory.pointArray[x]).__setitem__((_ji1 := y), (_jv1 := Point(x, y))) or _jv1)
                return point
        return locals()

    jr_module("org.allbinary.input.automation.PointFactory", _jdefine_PointFactory)

