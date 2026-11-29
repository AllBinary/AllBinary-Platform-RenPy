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
# package org.allbinary.logic.control.contraints

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.logic.control.contraints:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_MinMaxDoubleConstraintInterface():



        # Java interface
        class MinMaxDoubleConstraintInterface:


            def getMax(self) -> float:
                raise NotImplementedError()


            def getMin(self) -> float:
                raise NotImplementedError()


            def setMax(self, max: float) -> None:
                raise NotImplementedError()


            def setMin(self, min: float) -> None:
                raise NotImplementedError()
        return locals()

    jr_module("org.allbinary.logic.control.contraints.MinMaxDoubleConstraintInterface", _jdefine_MinMaxDoubleConstraintInterface)

