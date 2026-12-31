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

    def _jdefine_TestInputInterface():

        from java.lang.JavaRuntimeStatic import java_inherited_overloads
        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from org.allbinary.graphics.paint.PaintableInterface import PaintableInterface


        # Java interface
        @java_inherited_overloads
        class TestInputInterface(PaintableInterface):


            def up(self) -> None:
                raise NotImplementedError()


            def down(self) -> None:
                raise NotImplementedError()


            def left(self) -> None:
                raise NotImplementedError()


            def right(self) -> None:
                raise NotImplementedError()


            def strafeLeft(self) -> None:
                raise NotImplementedError()


            def strafeRight(self) -> None:
                raise NotImplementedError()
        return locals()

    jr_module("org.allbinary.game.input.TestInputInterface", _jdefine_TestInputInterface)

