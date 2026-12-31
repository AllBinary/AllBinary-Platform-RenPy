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
# package org.allbinary.game.input

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.game.input:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_SelectRTSLayerVisitorFactory():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from java.lang.JavaRuntimeStatic import lazy_static
        from org.allbinary.game.input.SelectRTSLayerVisitorFactoryInterface import SelectRTSLayerVisitorFactoryInterface


        class SelectRTSLayerVisitorFactory(SelectRTSLayerVisitorFactoryInterface):
            instance: SelectRTSLayerVisitorFactory = None


            @staticmethod
            def getInstance() -> SelectRTSLayerVisitorFactory:
                return SelectRTSLayerVisitorFactory.instance


            def __init__(self) -> None:
                pass


            def create(self, selectedRTSLayersPlayerGameInput: SelectedRTSLayersPlayerGameInput) -> Visitor:
                from org.allbinary.game.input.SelectRTSLayerVisitor import SelectRTSLayerVisitor
                from org.allbinary.logic.util.visitor.Visitor import Visitor
                return SelectRTSLayerVisitor()
        # from org.allbinary.logic.util.visitor.Visitor import Visitor


        def _SelectRTSLayerVisitorFactory_instance() -> object:
            return SelectRTSLayerVisitorFactory()

        lazy_static(SelectRTSLayerVisitorFactory, "instance", _SelectRTSLayerVisitorFactory_instance)
        return locals()

    jr_module("org.allbinary.game.input.SelectRTSLayerVisitorFactory", _jdefine_SelectRTSLayerVisitorFactory)

