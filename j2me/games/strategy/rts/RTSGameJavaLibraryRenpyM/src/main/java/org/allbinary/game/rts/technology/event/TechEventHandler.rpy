# 
# AllBinary Open License Version 1 
# Copyright (c) 2002 AllBinary 
#  
# By agreeing to this license you and any business entity you represent are 
# legally bound to the AllBinary Open License Version 1 legal agreement. 
#  
# You may obtain the AllBinary Open License Version 1 legal agreement from 
# AllBinary or the root directory of AllBinary's AllBinary Platform repository. 
#  
# Created By: Travis Berthelot  
# Generated Code Do Not Modify
# package org.allbinary.game.rts.technology.event

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.game.rts.technology.event:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_TechEventHandler():

        from java.lang.JavaRuntimeStatic import java_inherited_overloads
        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from java.lang.JavaRuntimeStatic import lazy_static
        from org.allbinary.logic.util.event.handler.BasicEventHandler import BasicEventHandler


        @java_inherited_overloads
        class TechEventHandler(BasicEventHandler):
            eventHandler: TechEventHandler = None


            def __init__(self) -> None:
                super().__init__()


            @staticmethod
            def getInstance() -> TechEventHandler:
                return TechEventHandler.eventHandler


            # throws Exception
            def process(self, eventObject: AllBinaryEventObject, eventListenerInterface: EventListenerInterface) -> None:
                from org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
                from org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
                techEventListenerInterface: TechEventListenerInterface = (eventListenerInterface)
                techEventListenerInterface.onTechEvent(eventObject)
        # from org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        # from org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface


        def _TechEventHandler_eventHandler() -> object:
            return TechEventHandler()

        lazy_static(TechEventHandler, "eventHandler", _TechEventHandler_eventHandler)
        return locals()

    jr_module("org.allbinary.game.rts.technology.event.TechEventHandler", _jdefine_TechEventHandler)

