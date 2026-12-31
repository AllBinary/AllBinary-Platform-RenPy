# 
# AllBinary Open License Version 1 
# Copyright (c) 2025 AllBinary 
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
# package org.allbinary.game.layer.pickup

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.game.layer.pickup:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_PickedUpLayerInterfaceFactoryBase():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from java.lang.JavaRuntimeStatic import lazy_static
        from org.allbinary.game.layer.pickup.PickedUpLayerInterfaceFactoryInterface import PickedUpLayerInterfaceFactoryInterface


        class PickedUpLayerInterfaceFactoryBase(PickedUpLayerInterfaceFactoryInterface):
            NULL_PICKED_UP_LAYER_FACTORY_BASE: PickedUpLayerInterfaceFactoryBase = None


            def getIconLayer(self) -> AllBinaryLayer:
                from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
                raise RuntimeError()


            def getAnimationInterface(self) -> Animation:
                from org.allbinary.animation.Animation import Animation
                raise RuntimeError()


            def getPickedUpLayerType(self) -> PickedUpLayerType:
                raise RuntimeError()
        # from org.allbinary.animation.Animation import Animation
        # from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer


        def _PickedUpLayerInterfaceFactoryBase_NULL_PICKED_UP_LAYER_FACTORY_BASE() -> object:
            return PickedUpLayerInterfaceFactoryBase()

        lazy_static(PickedUpLayerInterfaceFactoryBase, "NULL_PICKED_UP_LAYER_FACTORY_BASE", _PickedUpLayerInterfaceFactoryBase_NULL_PICKED_UP_LAYER_FACTORY_BASE)
        return locals()

    jr_module("org.allbinary.game.layer.pickup.PickedUpLayerInterfaceFactoryBase", _jdefine_PickedUpLayerInterfaceFactoryBase)

