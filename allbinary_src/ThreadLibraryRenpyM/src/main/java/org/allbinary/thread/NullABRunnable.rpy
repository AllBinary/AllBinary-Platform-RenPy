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
# package org.allbinary.thread

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.thread:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_NullABRunnable():

        from java.lang.JavaRuntimeStatic import java_inherited_overloads
        import threading
        from java.lang.JavaRuntimeStatic import lazy_static
        from org.allbinary.thread.ABRunnable import ABRunnable


        @java_inherited_overloads
        class NullABRunnable(ABRunnable):
            instance: NullABRunnable = None
            _lock = threading.RLock()

            def __init__(self) -> None:
                super().__init__()


            @staticmethod
            def getInstance() -> NullABRunnable:
                return NullABRunnable.instance


            def isRunning(self) -> bool:
                with self._lock:
                    return __class__.__dict__["_isRunning_unlocked"].__get__(self, __class__)()

            def _isRunning_unlocked(self) -> bool:
                return False


        def _NullABRunnable_instance() -> object:
            return NullABRunnable()

        lazy_static(NullABRunnable, "instance", _NullABRunnable_instance)
        return locals()

    jr_module("org.allbinary.thread.NullABRunnable", _jdefine_NullABRunnable)

