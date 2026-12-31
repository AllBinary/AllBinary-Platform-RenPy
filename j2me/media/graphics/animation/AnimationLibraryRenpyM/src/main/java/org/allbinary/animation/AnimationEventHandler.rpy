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
# package org.allbinary.animation

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.animation:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_AnimationEventHandler():

        from java.lang.JavaMonitor import java_monitor, java_wait
        from java.lang.JavaRuntimeStatic import java_inherited_overloads
        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        import threading
        from java.lang.JavaRuntimeStatic import lazy_static
        from org.allbinary.logic.util.event.handler.BasicEventHandler import BasicEventHandler


        @java_inherited_overloads
        class AnimationEventHandler(BasicEventHandler):
            CLASS_LOCK_OBJECT: SynchObject = None
            eventHandler: AnimationEventHandler = None
            _lock = threading.RLock()


            def __init__(self) -> None:
                super().__init__()


            @staticmethod
            def getInstance() -> AnimationEventHandler:
                with java_monitor(AnimationEventHandler.CLASS_LOCK_OBJECT):
                    return AnimationEventHandler.eventHandler
        # from org.allbinary.thread.SynchObject import SynchObject


        def _AnimationEventHandler_CLASS_LOCK_OBJECT() -> object:
            from org.allbinary.thread.SynchObject import SynchObject
            return SynchObject()

        lazy_static(AnimationEventHandler, "CLASS_LOCK_OBJECT", _AnimationEventHandler_CLASS_LOCK_OBJECT)

        def _AnimationEventHandler_eventHandler() -> object:
            return AnimationEventHandler()

        lazy_static(AnimationEventHandler, "eventHandler", _AnimationEventHandler_eventHandler)
        return locals()

    jr_module("org.allbinary.animation.AnimationEventHandler", _jdefine_AnimationEventHandler)

