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
# package org.allbinary.logic.system.hardware

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.logic.system.hardware:
    from __future__ import annotations
    from allbinary_renpy import jr_module, jr_publish

    def _jdefine_HardwareFactory():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from java.lang.JavaRuntimeStatic import lazy_static


        class HardwareFactory:
            instance: HardwareFactory = None

            def _init_fields(self) -> None:
                self.SINGLETON: HardwareInterface = NoHardware.getInstance()


            @staticmethod
            def getInstance_j0() -> HardwareFactory:
                return HardwareFactory.instance


            def __init__(self) -> None:
                __class__._init_fields(self)


            # throws Exception
            def getInstance_j1(self, os: OperatingSystemInterface) -> HardwareInterface:
                from org.allbinary.logic.system.os.OperatingSystemInterface import OperatingSystemInterface
                try:
                    return self.SINGLETON
                except Exception as e:
                    raise e

            def getInstance(self=None, *args):
                if self is None and not args: return __class__.getInstance_j0()
                implementation = __class__.__dict__.get("getInstance_j" + str(len(args)))
                if implementation is not None: return implementation.__get__(self, __class__)(*args)
                return super().getInstance(*args)
        # from org.allbinary.logic.system.os.OperatingSystemInterface import OperatingSystemInterface
        jr_publish("org.allbinary.logic.system.hardware.HardwareFactory", locals())
        from org.allbinary.logic.system.hardware.NoHardware import NoHardware


        def _HardwareFactory_instance() -> object:
            return HardwareFactory()

        lazy_static(HardwareFactory, "instance", _HardwareFactory_instance)
        return locals()

    jr_module("org.allbinary.logic.system.hardware.HardwareFactory", _jdefine_HardwareFactory)

