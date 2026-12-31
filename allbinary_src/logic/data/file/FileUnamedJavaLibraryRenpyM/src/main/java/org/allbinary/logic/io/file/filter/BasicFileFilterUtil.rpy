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
# package org.allbinary.logic.io.file.filter

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.logic.io.file.filter:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_BasicFileFilterUtil():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


        class BasicFileFilterUtil:


            def __init__(self) -> None:
                pass


            @staticmethod
            def getInstance(extension: str) -> FileFilter:
                from org.allbinary.logic.io.file.filter.VisitorFileFilter import VisitorFileFilter
                from org.allbinary.logic.io.file.visitor.IncludeFileExtensionsBooleanFileVisitor import IncludeFileExtensionsBooleanFileVisitor
                from org.allbinary.util.BasicArrayList import BasicArrayList
                from org.allbinary.util.BasicArrayListD import BasicArrayListD
                vector: BasicArrayList = BasicArrayListD()
                vector.add(extension)
                includeFileExtensionsBooleanFileVisitor: IncludeFileExtensionsBooleanFileVisitor = IncludeFileExtensionsBooleanFileVisitor(vector)
                return VisitorFileFilter(includeFileExtensionsBooleanFileVisitor)
        # from java.io.FileFilter import FileFilter
        # from org.allbinary.logic.io.file.visitor.IncludeFileExtensionsBooleanFileVisitor import IncludeFileExtensionsBooleanFileVisitor
        # from org.allbinary.util.BasicArrayList import BasicArrayList
        # from org.allbinary.util.BasicArrayListD import BasicArrayListD
        return locals()

    jr_module("org.allbinary.logic.io.file.filter.BasicFileFilterUtil", _jdefine_BasicFileFilterUtil)

