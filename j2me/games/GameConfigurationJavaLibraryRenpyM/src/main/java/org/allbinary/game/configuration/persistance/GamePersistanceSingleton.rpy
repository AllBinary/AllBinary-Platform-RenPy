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
# package org.allbinary.game.configuration.persistance

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.game.configuration.persistance:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_GamePersistanceSingleton():

        from java.lang.JavaRuntimeStatic import java_inherited_overloads
        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from java.lang.JavaRuntimeStatic import lazy_static
        from org.allbinary.game.configuration.persistance.KeyValuePersistance import KeyValuePersistance


        @java_inherited_overloads
        class GamePersistanceSingleton(KeyValuePersistance):
            GAME_PERSISTANCE: GamePersistanceSingleton = None


            @staticmethod
            def getInstance() -> GamePersistanceSingleton:
                return GamePersistanceSingleton.GAME_PERSISTANCE


            def __init__(self) -> None:
                from org.allbinary.game.configuration.persistance.GamePersistanceStrings import GamePersistanceStrings
                super().__init__(GamePersistanceStrings.getInstance().SAVED_GAME_RECORD_ID)


        def _GamePersistanceSingleton_GAME_PERSISTANCE() -> object:
            return GamePersistanceSingleton()

        lazy_static(GamePersistanceSingleton, "GAME_PERSISTANCE", _GamePersistanceSingleton_GAME_PERSISTANCE)
        return locals()

    jr_module("org.allbinary.game.configuration.persistance.GamePersistanceSingleton", _jdefine_GamePersistanceSingleton)

