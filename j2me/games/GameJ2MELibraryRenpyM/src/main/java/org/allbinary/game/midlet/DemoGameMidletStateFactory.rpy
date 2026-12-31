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
# package org.allbinary.game.midlet

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.game.midlet:
    from __future__ import annotations
    from allbinary_renpy import jr_module, jr_publish

    def _jdefine_DemoGameMidletStateFactory():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from java.lang.JavaRuntimeStatic import lazy_static


        class DemoGameMidletStateFactory:
            STATE: DemoGameMidletStateFactory = None

            def _init_fields(self) -> None:
                self.NONE: DemoGameMidletState = DemoGameMidletState()
                self.START_DEMO: DemoGameMidletState = DemoGameMidletState()
                self.START_GAME: DemoGameMidletState = DemoGameMidletState()
                self.START_INPUT_MAPPING: DemoGameMidletState = DemoGameMidletState()


            def __init__(self) -> None:
                __class__._init_fields(self)


            @staticmethod
            def getInstance() -> DemoGameMidletStateFactory:
                return DemoGameMidletStateFactory.STATE
        jr_publish("org.allbinary.game.midlet.DemoGameMidletStateFactory", locals())
        from org.allbinary.game.midlet.DemoGameMidletState import DemoGameMidletState


        def _DemoGameMidletStateFactory_STATE() -> object:
            return DemoGameMidletStateFactory()

        lazy_static(DemoGameMidletStateFactory, "STATE", _DemoGameMidletStateFactory_STATE)
        return locals()

    jr_module("org.allbinary.game.midlet.DemoGameMidletStateFactory", _jdefine_DemoGameMidletStateFactory)

