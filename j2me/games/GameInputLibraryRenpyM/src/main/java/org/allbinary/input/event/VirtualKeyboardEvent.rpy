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
# package org.allbinary.input.event

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.input.event:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_VirtualKeyboardEvent():

        from java.lang.JavaRuntimeStatic import java_inherited_overloads
        from org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject


        @java_inherited_overloads
        class VirtualKeyboardEvent(AllBinaryEventObject):


            def __init__(self, anyType: object) -> None:
                super().__init__(anyType)
        return locals()

    jr_module("org.allbinary.input.event.VirtualKeyboardEvent", _jdefine_VirtualKeyboardEvent)

