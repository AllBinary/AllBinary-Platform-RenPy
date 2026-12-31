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
# package org.allbinary.business.category.store.theme

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.business.category.store.theme:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_ThemeComparator():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from java.util.Comparator import Comparator


        class ThemeComparator(Comparator):


            def __init__(self) -> None:
                pass


            def compare(self, anyType: object, object2: object) -> int:
                string: str = anyType
                string2: str = object2
                return java_compare_to(string, string2)
        return locals()

    jr_module("org.allbinary.business.category.store.theme.ThemeComparator", _jdefine_ThemeComparator)

