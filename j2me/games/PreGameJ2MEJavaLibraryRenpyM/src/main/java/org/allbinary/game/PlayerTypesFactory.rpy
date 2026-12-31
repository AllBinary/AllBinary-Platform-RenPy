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
# package org.allbinary.game

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.game:
    from __future__ import annotations
    from allbinary_renpy import jr_module, jr_publish

    def _jdefine_PlayerTypesFactory():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from java.lang.JavaRuntimeStatic import lazy_static


        class PlayerTypesFactory:
            SINGLETON: PlayerTypesFactory = None

            def _init_fields(self) -> None:
                self.PLAYER_TYPE_ONE: PlayerType = PlayerType("Player Type One", 0)
                self.PLAYER_TYPE_TWO: PlayerType = PlayerType("Player Type Two", 1)
                self.PLAYER_TYPE_THREE: PlayerType = PlayerType("Player Type Three", 2)

            def __init__(self) -> None:
                __class__._init_fields(self)


            @staticmethod
            def getInstance() -> PlayerTypesFactory:
                return PlayerTypesFactory.SINGLETON
        jr_publish("org.allbinary.game.PlayerTypesFactory", locals())
        from org.allbinary.game.PlayerType import PlayerType


        def _PlayerTypesFactory_SINGLETON() -> object:
            return PlayerTypesFactory()

        lazy_static(PlayerTypesFactory, "SINGLETON", _PlayerTypesFactory_SINGLETON)
        return locals()

    jr_module("org.allbinary.game.PlayerTypesFactory", _jdefine_PlayerTypesFactory)

