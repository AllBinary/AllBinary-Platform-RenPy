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

    def _jdefine_GameInputMotionEventProcessorFactory():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


        class GameInputMotionEventProcessorFactory:


            @staticmethod
            def getInstance() -> BaseGameInputMotionEventProcessor:
                from org.allbinary.android.AndroidInfoFactory import AndroidInfoFactory
                from org.allbinary.android.input.motion.api1.GameInputMotionEventProcessorAPI1 import GameInputMotionEventProcessorAPI1
                from org.allbinary.android.input.motion.api5.GameInputMotionEventProcessorAPI5 import GameInputMotionEventProcessorAPI5
                SDK_VERSION: int = AndroidInfoFactory.getInstance().getVersion()
                if SDK_VERSION <= 4:
                    return GameInputMotionEventProcessorAPI1.getInstance()
                else:
                    return GameInputMotionEventProcessorAPI5.getInstance()
        # from org.allbinary.android.AndroidInfoFactory import AndroidInfoFactory
        # from org.allbinary.android.input.motion.api1.GameInputMotionEventProcessorAPI1 import GameInputMotionEventProcessorAPI1
        # from org.allbinary.android.input.motion.api5.GameInputMotionEventProcessorAPI5 import GameInputMotionEventProcessorAPI5
        return locals()

    jr_module("org.allbinary.android.input.motion.GameInputMotionEventProcessorFactory", _jdefine_GameInputMotionEventProcessorFactory)

