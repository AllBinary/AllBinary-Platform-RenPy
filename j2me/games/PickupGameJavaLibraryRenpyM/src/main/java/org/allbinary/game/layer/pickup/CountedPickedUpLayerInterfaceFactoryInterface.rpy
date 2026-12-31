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
# package org.allbinary.game.layer.pickup

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.game.layer.pickup:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_CountedPickedUpLayerInterfaceFactoryInterface():

        from java.lang.JavaRuntimeStatic import java_inherited_overloads
        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from java.lang.JavaRuntimeStatic import java_bases
        from org.allbinary.layer.LayerInterfaceFactoryInterface import LayerInterfaceFactoryInterface
        from org.allbinary.game.layer.pickup.PickedUpLayerInterfaceFactoryInterface import PickedUpLayerInterfaceFactoryInterface


        # Java interface
        @java_inherited_overloads
        class CountedPickedUpLayerInterfaceFactoryInterface(*java_bases(PickedUpLayerInterfaceFactoryInterface, LayerInterfaceFactoryInterface)):


            def getId(self) -> int:
                raise NotImplementedError()


            def getTotal(self) -> int:
                raise NotImplementedError()
        return locals()

    jr_module("org.allbinary.game.layer.pickup.CountedPickedUpLayerInterfaceFactoryInterface", _jdefine_CountedPickedUpLayerInterfaceFactoryInterface)

