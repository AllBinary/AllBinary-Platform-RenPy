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
# package org.allbinary.input.magnetic.field

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.input.magnetic.field:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_NoMagneticFieldSensor():

        from java.lang.JavaRuntimeStatic import java_inherited_overloads
        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from java.lang.JavaRuntimeStatic import java_bases
        from org.allbinary.input.AllBinarySensorListener import AllBinarySensorListener
        from org.allbinary.input.magnetic.field.AllBinaryMagneticFieldSensor import AllBinaryMagneticFieldSensor


        @java_inherited_overloads
        class NoMagneticFieldSensor(*java_bases(AllBinaryMagneticFieldSensor, AllBinarySensorListener)):

            def __init__(self) -> None:
                super().__init__()


            # throws Exception
            def getOrientation(self) -> Orientation:
                from org.allbinary.logic.math.Orientation import Orientation
                return Orientation.NONE


            def onSensorChange(self) -> None:
                pass
        # from org.allbinary.logic.math.Orientation import Orientation
        return locals()

    jr_module("org.allbinary.input.magnetic.field.NoMagneticFieldSensor", _jdefine_NoMagneticFieldSensor)

