# 
# AllBinary Open License Version 1 
# Copyright (c) 2003 AllBinary 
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
# package org.allbinary.game.layer

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.game.layer:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_SteeringVisitor():

        from java.lang.JavaRuntimeStatic import java_inherited_overloads
        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from org.allbinary.logic.util.visitor.Visitor import Visitor


        @java_inherited_overloads
        class SteeringVisitor(Visitor):
            def _java_defaults(self):
                vars(self).setdefault("list_", None)

            def _init_fields(self) -> None:
                from org.allbinary.util.BasicArrayListD import BasicArrayListD
                self.list_: BasicArrayList = BasicArrayListD()

            def __init__(self) -> None:
                __class__._java_defaults(self)
                super().__init__()
                __class__._init_fields(self)


            def getList(self) -> BasicArrayList:
                from org.allbinary.util.BasicArrayList import BasicArrayList
                return self.list_
        # from org.allbinary.util.BasicArrayList import BasicArrayList
        # from org.allbinary.util.BasicArrayListD import BasicArrayListD
        return locals()

    jr_module("org.allbinary.game.layer.SteeringVisitor", _jdefine_SteeringVisitor)

