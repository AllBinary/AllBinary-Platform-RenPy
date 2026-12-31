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
# package org.allbinary.input.motion.gesture.observer

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.input.motion.gesture.observer:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_MotionEventCircularPool():

        from java.lang.JavaMonitor import java_monitor, java_wait
        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        import threading


        class MotionEventCircularPool:
            _lock = threading.RLock()

            def _init_fields(self) -> None:
                from org.allbinary.game.input.InputFactory import InputFactory
                from org.allbinary.input.motion.gesture.TouchMotionGestureFactory import TouchMotionGestureFactory
                from org.allbinary.logic.util.event.AllBinaryEventCircularPool import AllBinaryEventCircularPool
                from org.allbinary.thread.SynchObject import SynchObject
                self.lockObject: SynchObject = SynchObject()
                self.MIN: int = TouchMotionGestureFactory.getInstance().LAST_MOTION.getId()
                self.eventPool: AllBinaryEventCircularPool = AllBinaryEventCircularPool((((((InputFactory.getInstance().MAX - 1) - self.MIN) + 0x80000000) & 0xFFFFFFFF) - 0x80000000))


            @staticmethod
            def createPool(id: int) -> MotionEventCircularPool:
                return MotionEventCircularPool(id)


            def __init__(self, id: int) -> None:
                from org.allbinary.input.motion.gesture.observer.MotionEventFactory import MotionEventFactory
                __class__._init_fields(self)
                self.eventPool.initAllBinaryEventCircularPool(MotionEventFactory(self.eventPool, id))


            # throws Exception
            def getInstance(self, motionGestureInput: MotionGestureInput) -> MotionGestureEvent:
                from org.allbinary.input.motion.gesture.MotionGestureInput import MotionGestureInput
                with java_monitor(self.lockObject):
                    return self.eventPool.getInstance(motionGestureInput.getId() - self.MIN)
        # from org.allbinary.game.input.InputFactory import InputFactory
        # from org.allbinary.input.motion.gesture.MotionGestureInput import MotionGestureInput
        # from org.allbinary.input.motion.gesture.TouchMotionGestureFactory import TouchMotionGestureFactory
        # from org.allbinary.logic.util.event.AllBinaryEventCircularPool import AllBinaryEventCircularPool
        # from org.allbinary.thread.SynchObject import SynchObject
        return locals()

    jr_module("org.allbinary.input.motion.gesture.observer.MotionEventCircularPool", _jdefine_MotionEventCircularPool)

