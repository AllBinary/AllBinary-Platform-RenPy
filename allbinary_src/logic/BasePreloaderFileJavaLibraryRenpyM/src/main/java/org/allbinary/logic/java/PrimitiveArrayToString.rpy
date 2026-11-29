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
# package org.allbinary.logic.java

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.logic.java:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_PrimitiveArrayToString():



        class PrimitiveArrayToString:


            @staticmethod
            def toString(floats: list[float]) -> str:
                from org.allbinary.logic.string.StringMaker import StringMaker
                stringBuffer: StringMaker = StringMaker()
                for index in range(0, len(floats)):
                    stringBuffer.appendfloat(floats[index])
                return str(stringBuffer)
        # from org.allbinary.logic.string.StringMaker import StringMaker
        return locals()

    jr_module("org.allbinary.logic.java.PrimitiveArrayToString", _jdefine_PrimitiveArrayToString)

