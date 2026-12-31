# Generated Code Do Not Modify
# package org.allbinary.thread

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.thread:
    from __future__ import annotations
    from allbinary_renpy import jr_module, jr_publish

    def _jdefine_ThreadObjectUtil():

        from java.lang.JavaMonitor import java_monitor, java_wait
        from java.lang.JavaThread import JavaThread
        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        import threading
        from java.lang.JavaRuntimeStatic import lazy_static


        class ThreadObjectUtil:
            instance: ThreadObjectUtil = None

            def _init_fields(self) -> None:
                self.NULL_PRIORITY_RUNNABLE: PriorityRunnable = NullPriorityRunnable()

            def __init__(self) -> None:
                __class__._init_fields(self)


            @staticmethod
            def getInstance() -> ThreadObjectUtil:
                return ThreadObjectUtil.instance


            def notifyObject(self, anyType: object) -> None:
                java_monitor(anyType).notify()


            # throws Exception
            def waitObject(self, anyType: object) -> None:
                java_wait(anyType)


            # throws Exception
            def waitObjectFor(self, anyType: object, delay: long) -> None:
                from org.allbinary.TsUtil import TsUtil
                TsUtil.getInstance().waitFor(anyType, delay)


            def processThread(self, runnable: object) -> None:
                thread: JavaThread = JavaThread(target=runnable.run)
                thread.start()
        # from org.allbinary.TsUtil import TsUtil
        jr_publish("org.allbinary.thread.ThreadObjectUtil", locals())
        from org.allbinary.thread.NullPriorityRunnable import NullPriorityRunnable


        def _ThreadObjectUtil_instance() -> object:
            return ThreadObjectUtil()

        lazy_static(ThreadObjectUtil, "instance", _ThreadObjectUtil_instance)
        return locals()

    jr_module("org.allbinary.thread.ThreadObjectUtil", _jdefine_ThreadObjectUtil)

