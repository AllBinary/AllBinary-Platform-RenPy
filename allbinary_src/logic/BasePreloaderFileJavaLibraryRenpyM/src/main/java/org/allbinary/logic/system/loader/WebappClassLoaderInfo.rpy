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
# package org.allbinary.logic.system.loader

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.logic.system.loader:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_WebappClassLoaderInfo():

        from java.lang.JavaMonitor import java_monitor, java_wait
        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        import threading
        from java.lang.ClassLoader import ClassLoader
        from java.lang.JavaRuntimeStatic import lazy_static


        class WebappClassLoaderInfo:
            CLASS_LOCK_OBJECT: SynchObject = None
            classLoader: object = None
            _lock = threading.RLock()


            def __init__(self) -> None:
                pass


            @staticmethod
            def setLoader(classLoader: ClassLoader) -> None:
                with java_monitor(WebappClassLoaderInfo.CLASS_LOCK_OBJECT):
                    WebappClassLoaderInfo.classLoader = classLoader


            @staticmethod
            def getLoader() -> ClassLoader:
                with java_monitor(WebappClassLoaderInfo.CLASS_LOCK_OBJECT):
                    return WebappClassLoaderInfo.classLoader
        # from org.allbinary.logic.NullUtil import NullUtil
        # from org.allbinary.thread.SynchObject import SynchObject


        def _WebappClassLoaderInfo_CLASS_LOCK_OBJECT() -> object:
            from org.allbinary.thread.SynchObject import SynchObject
            return SynchObject()

        lazy_static(WebappClassLoaderInfo, "CLASS_LOCK_OBJECT", _WebappClassLoaderInfo_CLASS_LOCK_OBJECT)

        def _WebappClassLoaderInfo_classLoader() -> object:
            from org.allbinary.logic.NullUtil import NullUtil
            return NullUtil.getInstance().NULL_OBJECT

        lazy_static(WebappClassLoaderInfo, "classLoader", _WebappClassLoaderInfo_classLoader)
        return locals()

    jr_module("org.allbinary.logic.system.loader.WebappClassLoaderInfo", _jdefine_WebappClassLoaderInfo)

