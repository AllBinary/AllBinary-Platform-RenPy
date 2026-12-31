# 
# AllBinary Open License Version 1 
# Copyright (c) 2025 AllBinary 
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
# package org.allbinary.game.input.mapping.event

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.game.input.mapping.event:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_NullInputMappingEventListener():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from java.lang.JavaRuntimeStatic import lazy_static
        from org.allbinary.game.input.mapping.event.InputMappingEventListenerInterface import InputMappingEventListenerInterface


        class NullInputMappingEventListener(InputMappingEventListenerInterface):
            NULL_INPUT_MAPPING_EVENT_LISTENER: NullInputMappingEventListener = None


            # throws Exception
            def onInputMappingEvent(self, inputMappingEvent: InputMappingEvent) -> None:
                pass


            def onEvent(self, eventObject: AllBinaryEventObject) -> None:
                from org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
                pass
        # from org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject


        def _NullInputMappingEventListener_NULL_INPUT_MAPPING_EVENT_LISTENER() -> object:
            return NullInputMappingEventListener()

        lazy_static(NullInputMappingEventListener, "NULL_INPUT_MAPPING_EVENT_LISTENER", _NullInputMappingEventListener_NULL_INPUT_MAPPING_EVENT_LISTENER)
        return locals()

    jr_module("org.allbinary.game.input.mapping.event.NullInputMappingEventListener", _jdefine_NullInputMappingEventListener)

