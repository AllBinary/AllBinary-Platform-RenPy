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
# package org.allbinary.logic.system.os

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.logic.system.os:
    from __future__ import annotations
    from allbinary_renpy import jr_module, jr_publish

    def _jdefine_OperatingSystemFactory():

        from java.lang.System import System
        import threading
        from java.lang.JavaRuntimeStatic import lazy_static


        class OperatingSystemFactory:
            instance: OperatingSystemFactory = None
            _lock = threading.RLock()

            def _init_fields(self) -> None:
                from org.allbinary.logic.communication.log.LogUtil import LogUtil
                self.logUtil: LogUtil = LogUtil.getInstance()
                self.genericOperatingSystem: GenericOperatingSystem = NoOperatingSystem.NO_OPERATING_SYSTEM


            @staticmethod
            def getInstance() -> OperatingSystemFactory:
                return OperatingSystemFactory.instance


            def __init__(self) -> None:
                __class__._init_fields(self)


            def getOperatingSystemInstance(self) -> GenericOperatingSystem:
                with self._lock:
                    return __class__.__dict__["_getOperatingSystemInstance_unlocked"].__get__(self, __class__)()

            def _getOperatingSystemInstance_unlocked(self) -> GenericOperatingSystem:
                from org.allbinary.logic.string.StringMaker import StringMaker
                from org.allbinary.string.CommonStrings import CommonStrings
                commonStrings: CommonStrings = CommonStrings.getInstance()
                try:
                    osString: str = str(StringMaker().append("OperatingSystem Info: ").append(str(self.genericOperatingSystem)))
                    print(osString)
                    self.logUtil.putF(osString, self, commonStrings.GET_INSTANCE)
                except Exception as e:
                    self.logUtil.put(commonStrings.EXCEPTION, self, commonStrings.GET_INSTANCE, e)
                return self.genericOperatingSystem
        # from org.allbinary.logic.communication.log.LogUtil import LogUtil
        # from org.allbinary.logic.string.StringMaker import StringMaker
        # from org.allbinary.string.CommonStrings import CommonStrings
        jr_publish("org.allbinary.logic.system.os.OperatingSystemFactory", locals())
        from org.allbinary.logic.system.os.NoOperatingSystem import NoOperatingSystem


        def _OperatingSystemFactory_instance() -> object:
            return OperatingSystemFactory()

        lazy_static(OperatingSystemFactory, "instance", _OperatingSystemFactory_instance)
        return locals()

    jr_module("org.allbinary.logic.system.os.OperatingSystemFactory", _jdefine_OperatingSystemFactory)

