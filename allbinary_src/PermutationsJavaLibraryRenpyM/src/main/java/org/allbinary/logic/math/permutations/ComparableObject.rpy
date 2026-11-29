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
# package org.allbinary.logic.math.permutations

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.logic.math.permutations:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_ComparableObject():



        class ComparableObject(object):


            def compareTo(self, anyType: object) -> int:
                from org.allbinary.TsUtil import TsUtil
                if TsUtil.getInstance().hashCode(self) < TsUtil.getInstance().hashCode(anyType):
                    return -1
                elif TsUtil.getInstance().hashCode(self) > TsUtil.getInstance().hashCode(anyType):
                    return 1
                return 0
        # from org.allbinary.TsUtil import TsUtil
        return locals()

    jr_module("org.allbinary.logic.math.permutations.ComparableObject", _jdefine_ComparableObject)

