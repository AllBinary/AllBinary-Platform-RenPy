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
# package org.allbinary.logic.math.vector

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.logic.math.vector:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_MathVectorInterface():



        # Java interface
        class MathVectorInterface:


            def getDirection(self) -> int:
                raise NotImplementedError()


            def getMagnitude(self) -> BasicDecimal:
                from org.allbinary.logic.math.BasicDecimal import BasicDecimal
                raise NotImplementedError()


            def getResult(self) -> BasicDecimal:
                from org.allbinary.logic.math.BasicDecimal import BasicDecimal
                raise NotImplementedError()
        # from org.allbinary.logic.math.BasicDecimal import BasicDecimal
        return locals()

    jr_module("org.allbinary.logic.math.vector.MathVectorInterface", _jdefine_MathVectorInterface)

