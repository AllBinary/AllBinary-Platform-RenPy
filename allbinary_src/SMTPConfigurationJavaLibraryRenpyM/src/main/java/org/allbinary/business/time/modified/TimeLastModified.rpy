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
# package org.allbinary.business.time.modified

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.business.time.modified:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_TimeLastModified():

        from java.lang.JavaRuntimeStatic import java_inherited_overloads
        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
        from org.allbinary.business.time.Time import Time


        @java_inherited_overloads
        class TimeLastModified(Time):

            def __init__(self, *args) -> None:
                if len(args) == 1:
                    __class__.__jconstructor1(self, *args)

            def __jconstructor1(self, *args) -> None:
                if True and (args[0] is None or isinstance(args[0], str)):
                    __class__._constructor1_1(self, *args)
                else:
                    __class__._constructor1_2(self, *args)


            def _constructor1_1(self, time: str) -> None:
                super().__init__(java_parse_int(time, 10, 64))


            def _constructor1_2(self, time: long) -> None:
                super().__init__(time)
        return locals()

    jr_module("org.allbinary.business.time.modified.TimeLastModified", _jdefine_TimeLastModified)

