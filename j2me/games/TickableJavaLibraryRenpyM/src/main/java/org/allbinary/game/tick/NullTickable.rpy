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
# package org.allbinary.game.tick

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.game.tick:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_NullTickable():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from java.lang.JavaRuntimeStatic import lazy_static
        from org.allbinary.game.tick.TickableInterface import TickableInterface


        class NullTickable(TickableInterface):
            SINGLETON: NullTickable = None

            def _init_fields(self) -> None:
                self.NAME: str = "NulLTickable"

            def __init__(self) -> None:
                __class__._init_fields(self)


            @staticmethod
            def getInstance() -> NullTickable:
                return NullTickable.SINGLETON


            # throws Exception
            def processTick(self, allBinaryLayerManager: AllBinaryLayerManager) -> None:
                from org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
                pass


            def getName(self) -> str:
                return self.NAME
        # from org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager


        def _NullTickable_SINGLETON() -> object:
            return NullTickable()

        lazy_static(NullTickable, "SINGLETON", _NullTickable_SINGLETON)
        return locals()

    jr_module("org.allbinary.game.tick.NullTickable", _jdefine_NullTickable)

