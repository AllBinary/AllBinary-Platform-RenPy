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

    def _jdefine_NoSound():

        from java.lang.JavaRuntimeStatic import java_inherited_overloads
        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from java.lang.JavaRuntimeStatic import lazy_static
        from org.allbinary.media.audio.Sound import Sound


        @java_inherited_overloads
        class NoSound(Sound):
            instance: NoSound = None


            @staticmethod
            def getInstance() -> NoSound:
                return NoSound.instance


            def __init__(self) -> None:
                from org.allbinary.media.audio.NoPlayer import NoPlayer
                from org.allbinary.logic.string.StringUtil import StringUtil
                super().__init__(StringUtil.getInstance().EMPTY_STRING)
                self.setPlayerP(NoPlayer.NO_PLAYER)
        # from org.allbinary.logic.string.StringUtil import StringUtil


        def _NoSound_instance() -> object:
            return NoSound()

        lazy_static(NoSound, "instance", _NoSound_instance)
        return locals()

    jr_module("org.allbinary.media.audio.NoSound", _jdefine_NoSound)

