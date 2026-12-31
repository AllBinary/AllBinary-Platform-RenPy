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
# package org.allbinary.logic.java.anyType

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.logic.java.anyType:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_ParamsUtil():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string


        class ParamsUtil:


            def __init__(self) -> None:
                pass


            @staticmethod
            def viewParams(params: list[type]) -> str:
                from org.allbinary.logic.string.StringMaker import StringMaker
                if params is not None:
                    stringBuffer: StringMaker = StringMaker()
                    for index in range(0, len(params)):
                        stringBuffer.append(" ")
                        stringBuffer.append(__import__("java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(params[index]))
                    return str(stringBuffer)
                else:
                    return "Params Null"
        # from org.allbinary.logic.string.StringMaker import StringMaker
        return locals()

    jr_module("org.allbinary.logic.java.anyType.ParamsUtil", _jdefine_ParamsUtil)

