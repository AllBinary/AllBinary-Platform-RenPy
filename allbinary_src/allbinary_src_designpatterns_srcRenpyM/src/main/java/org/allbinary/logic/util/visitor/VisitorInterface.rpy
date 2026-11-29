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
# package org.allbinary.logic.util.visitor

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.logic.util.visitor:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_VisitorInterface():



        # Java interface
        class VisitorInterface:


            def visit(self, anyType: object) -> object:
                raise NotImplementedError()
        return locals()

    jr_module("org.allbinary.logic.util.visitor.VisitorInterface", _jdefine_VisitorInterface)

