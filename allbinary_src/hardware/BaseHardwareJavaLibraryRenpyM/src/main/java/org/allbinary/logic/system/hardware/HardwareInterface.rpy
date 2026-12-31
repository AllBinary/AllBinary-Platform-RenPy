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
    from allbinary_renpy import jr_module

    def _jdefine_HardwareInterface():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


        # Java interface
        class HardwareInterface:


            def getComponent(self, index: int) -> HardwareComponentInterface:
                from org.allbinary.logic.system.hardware.components.interfaces.HardwareComponentInterface import HardwareComponentInterface
                raise NotImplementedError()


            def toString(self) -> str:
                raise NotImplementedError()

            def __str__(self) -> str:
                return self.toString()


            def compareTo(self, hardwareInterface: HardwareInterface) -> bool:
                raise NotImplementedError()


            def difference(self, hardwareInterface: HardwareInterface) -> ABHashtable[object, object]:
                from org.allbinary.util.ABHashtable import ABHashtable
                raise NotImplementedError()
        # from org.allbinary.logic.system.hardware.components.interfaces.HardwareComponentInterface import HardwareComponentInterface
        # from org.allbinary.util.ABHashtable import ABHashtable
        return locals()

    jr_module("org.allbinary.logic.system.hardware.HardwareInterface", _jdefine_HardwareInterface)

