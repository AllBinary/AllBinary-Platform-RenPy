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
# package org.allbinary.business.category.hierarchy

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.business.category.hierarchy:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_CategoryHierarchyInterface():



        # Java interface
        class CategoryHierarchyInterface:


            def getLevel(self) -> int:
                raise NotImplementedError()


            def getLevelString(self) -> str:
                raise NotImplementedError()


            def getRoot(self) -> CategoryInterface:
                from org.allbinary.business.category.CategoryInterface import CategoryInterface
                raise NotImplementedError()


            def getParent(self) -> CategoryInterface:
                from org.allbinary.business.category.CategoryInterface import CategoryInterface
                raise NotImplementedError()


            def setLevel(self, level: int) -> None:
                raise NotImplementedError()


            def setRoot(self, categoryInterface: CategoryInterface) -> None:
                from org.allbinary.business.category.CategoryInterface import CategoryInterface
                raise NotImplementedError()


            def setParent(self, categoryInterface: CategoryInterface) -> None:
                from org.allbinary.business.category.CategoryInterface import CategoryInterface
                raise NotImplementedError()
        # from org.allbinary.business.category.CategoryInterface import CategoryInterface
        return locals()

    jr_module("org.allbinary.business.category.hierarchy.CategoryHierarchyInterface", _jdefine_CategoryHierarchyInterface)

