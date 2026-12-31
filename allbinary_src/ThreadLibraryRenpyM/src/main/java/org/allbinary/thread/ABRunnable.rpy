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
# package org.allbinary.thread

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.thread:
    from __future__ import annotations
    from allbinary_renpy import jr_module, jr_publish

    def _jdefine_ABRunnable():

        from java.lang.JavaMonitor import java_monitor, java_wait
        from java.lang.JavaThread import JavaThread
        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        import threading
        from org.allbinary.thread.RunnableInterface import RunnableInterface


        class ABRunnable(RunnableInterface):
            _lock = threading.RLock()

            def _init_fields(self) -> None:
                self.lockObject: SynchObject = SynchObject()
                self.running: bool = False

            def __init__(self) -> None:
                __class__._init_fields(self)


            def setThread(self, thread: JavaThread) -> None:
                pass


            def isRunning(self) -> bool:
                with java_monitor(self.lockObject):
                    return self.running


            def setRunning(self, running: bool) -> None:
                with java_monitor(self.lockObject):
                    self.running = running


            def run(self) -> None:
                pass


            def getType(self) -> int:
                return -1
        jr_publish("org.allbinary.thread.ABRunnable", locals())
        from org.allbinary.thread.SynchObject import SynchObject
        return locals()

    jr_module("org.allbinary.thread.ABRunnable", _jdefine_ABRunnable)

