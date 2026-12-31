# 
# AllBinary Open License Version 1 
# Copyright (c) 2022 AllBinary 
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
# package org.allbinary.media.audio

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.media.audio:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_PlayerStateUtil():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from java.lang.JavaRuntimeStatic import lazy_static


        class PlayerStateUtil:
            instance: PlayerStateUtil = None

            def _init_fields(self) -> None:
                from org.allbinary.string.CommonStrings import CommonStrings
                self.commonStrings: CommonStrings = CommonStrings.getInstance()
                self.UNREALIZED: str = "UNREALIZED"
                self.REALIZED: str = "REALIZED"
                self.PREFETCHED: str = "PREFETCHED"
                self.STARTED: str = "STARTED"
                self.CLOSED: str = "CLOSED"

            def __init__(self) -> None:
                __class__._init_fields(self)


            @staticmethod
            def getInstance() -> PlayerStateUtil:
                return PlayerStateUtil.instance


            def convert(self, state: int) -> str:
                from javax.microedition.media.Player import Player
                if state == Player.UNREALIZED:
                    return self.UNREALIZED
                elif state == Player.REALIZED:
                    return self.REALIZED
                elif state == Player.PREFETCHED:
                    return self.PREFETCHED
                elif state == Player.STARTED:
                    return self.STARTED
                elif state == Player.CLOSED:
                    return self.CLOSED
                return self.commonStrings.UNKNOWN
        # from javax.microedition.media.Player import Player
        # from org.allbinary.string.CommonStrings import CommonStrings


        def _PlayerStateUtil_instance() -> object:
            return PlayerStateUtil()

        lazy_static(PlayerStateUtil, "instance", _PlayerStateUtil_instance)
        return locals()

    jr_module("org.allbinary.media.audio.PlayerStateUtil", _jdefine_PlayerStateUtil)

