# 
# AllBinary Open License Version 1 
# Copyright (c) 2025 AllBinary 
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
# package org.osgi.framework

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.osgi.framework:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_NullServiceReference():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


        class NullServiceReference:


            def getProperty(self, key: str) -> object:
                from org.allbinary.logic.NullUtil import NullUtil
                return NullUtil.getInstance().NULL_OBJECT


            def getPropertyKeys(self) -> list[str]:
                from org.allbinary.logic.string.StringUtil import StringUtil
                return StringUtil.getInstance().getArrayInstance()


            def compareTo(self, o: object) -> int:
                raise RuntimeError()
        # from org.allbinary.logic.NullUtil import NullUtil
        # from org.allbinary.logic.string.StringUtil import StringUtil
        return locals()

    jr_module("org.osgi.framework.NullServiceReference", _jdefine_NullServiceReference)

