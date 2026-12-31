#
# AllBinary Open License Version 1
# Copyright (c) 2009 AllBinary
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
# package org.allbinary.android.input.motion

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.android.input.motion:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_GameInputMotionInfo():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


        class GameInputMotionInfo:

            def _init_fields(self) -> None:
                if "MAX_API" not in vars(self): self.MAX_API: int = 0
                if "MAX_POINTERS" not in vars(self): self.MAX_POINTERS: int = 0


            def __init__(self, maxApi: int, maxPointers: int) -> None:
                __class__._init_fields(self)
                self.MAX_API = maxApi
                self.MAX_POINTERS = maxPointers
        return locals()

    jr_module("org.allbinary.android.input.motion.GameInputMotionInfo", _jdefine_GameInputMotionInfo)

