# Generated Code Do Not Modify
# package org.allbinary.game.input

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.game.input:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_CompleteMotionGestureInputEventListener():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from org.allbinary.game.input.CompleteMotionGestureInputEventListenerInterface import CompleteMotionGestureInputEventListenerInterface


        class CompleteMotionGestureInputEventListener(CompleteMotionGestureInputEventListenerInterface):


            def onEvent(self, eventObject: AllBinaryEventObject) -> None:
                from org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
                pass


            def onCompleteMotionGestureInputEvent(self, completeMotionGestureInputEvent: CompleteMotionGestureInputEvent) -> None:
                pass
        # from org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        return locals()

    jr_module("org.allbinary.game.input.CompleteMotionGestureInputEventListener", _jdefine_CompleteMotionGestureInputEventListener)

