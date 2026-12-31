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

    def _jdefine_NullIndexedAnimationInner():

        from java.lang.JavaRuntimeStatic import java_inherited_overloads
        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from org.allbinary.animation.NullIndexedAnimation import NullIndexedAnimation


        @java_inherited_overloads
        class NullIndexedAnimationInner(NullIndexedAnimation):


            def __init__(self) -> None:
                from org.allbinary.animation.IndexedAnimationBehavior import IndexedAnimationBehavior
                super().__init__(IndexedAnimationBehavior(1, 250))


            def paintXY(self, graphics: Graphics, x: int, y: int) -> None:
                from javax.microedition.lcdui.Graphics import Graphics
                pass
        # from javax.microedition.lcdui.Graphics import Graphics
        return locals()

    jr_module("org.allbinary.animation.NullIndexedAnimationInner", _jdefine_NullIndexedAnimationInner)

