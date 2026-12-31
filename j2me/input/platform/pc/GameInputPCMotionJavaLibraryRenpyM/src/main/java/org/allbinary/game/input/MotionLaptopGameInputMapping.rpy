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
# package org.allbinary.game.input

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.game.input:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_MotionLaptopGameInputMapping():

        from java.lang.JavaRuntimeStatic import java_inherited_overloads
        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from org.allbinary.game.input.PCGameInputMapping import PCGameInputMapping


        @java_inherited_overloads
        class MotionLaptopGameInputMapping(PCGameInputMapping):

            def __init__(self) -> None:
                super().__init__()


            def getDefault(self) -> InputToGameKeyMapping:
                from org.allbinary.game.input.MotionLaptopDefaultGameInputMapping import MotionLaptopDefaultGameInputMapping
                from org.allbinary.game.input.mapping.InputToGameKeyMapping import InputToGameKeyMapping
                return MotionLaptopDefaultGameInputMapping().getInputMapping()
        # from org.allbinary.game.input.mapping.InputToGameKeyMapping import InputToGameKeyMapping
        return locals()

    jr_module("org.allbinary.game.input.MotionLaptopGameInputMapping", _jdefine_MotionLaptopGameInputMapping)

