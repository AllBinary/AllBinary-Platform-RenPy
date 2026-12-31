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
# package org.allbinary.game.init

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.game.init:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_BasicBuildGameInitializerFactory():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from java.lang.JavaRuntimeStatic import lazy_static
        from org.allbinary.game.init.GameInitializationInterfaceFactoryInterface import GameInitializationInterfaceFactoryInterface


        class BasicBuildGameInitializerFactory(GameInitializationInterfaceFactoryInterface):
            NULL_BASE_BUILD_GMAE_INITIALIZER_FACTORY: BasicBuildGameInitializerFactory = None


            def getInstance(self) -> GameInitializationInterface:
                from org.allbinary.game.init.BaseGameInitialization import BaseGameInitialization
                return BaseGameInitialization.NULL_BASE_GAME_INITIALIZATION


        def _BasicBuildGameInitializerFactory_NULL_BASE_BUILD_GMAE_INITIALIZER_FACTORY() -> object:
            return BasicBuildGameInitializerFactory()

        lazy_static(BasicBuildGameInitializerFactory, "NULL_BASE_BUILD_GMAE_INITIALIZER_FACTORY", _BasicBuildGameInitializerFactory_NULL_BASE_BUILD_GMAE_INITIALIZER_FACTORY)
        return locals()

    jr_module("org.allbinary.game.init.BasicBuildGameInitializerFactory", _jdefine_BasicBuildGameInitializerFactory)

