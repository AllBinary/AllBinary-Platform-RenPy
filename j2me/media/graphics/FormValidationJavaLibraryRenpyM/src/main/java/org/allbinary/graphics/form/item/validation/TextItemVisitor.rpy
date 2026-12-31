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
# package org.allbinary.graphics.form.item.validation

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.graphics.form.item.validation:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_TextItemVisitor():

        from java.lang.JavaRuntimeStatic import java_inherited_overloads
        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from org.allbinary.logic.util.visitor.Visitor import Visitor


        @java_inherited_overloads
        class TextItemVisitor(Visitor):


            def __init__(self) -> None:
                super().__init__()


            def visit(self, anyType: object) -> object:
                from org.allbinary.logic.java.bool.BooleanFactory import BooleanFactory
                value: str = anyType
                if len(value) < 2:
                    return BooleanFactory.getInstance().TRUE
                else:
                    return BooleanFactory.getInstance().FALSE
        # from org.allbinary.logic.java.bool.BooleanFactory import BooleanFactory
        return locals()

    jr_module("org.allbinary.graphics.form.item.validation.TextItemVisitor", _jdefine_TextItemVisitor)

