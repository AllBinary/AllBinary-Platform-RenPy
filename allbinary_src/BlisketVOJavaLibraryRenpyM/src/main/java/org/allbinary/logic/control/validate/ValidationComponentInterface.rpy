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
# package org.allbinary.logic.control.validate

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.logic.control.validate:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_ValidationComponentInterface():

        from java.lang.JavaRuntimeStatic import java_inherited_overloads
        from java.lang.JavaRuntimeStatic import java_bases
        from org.allbinary.logic.visual.transform.TransformInterface import TransformInterface
        from org.allbinary.logic.control.validate.ValidationInterface import ValidationInterface


        # Java interface
        @java_inherited_overloads
        class ValidationComponentInterface(*java_bases(TransformInterface, ValidationInterface)):
            pass
        return locals()

    jr_module("org.allbinary.logic.control.validate.ValidationComponentInterface", _jdefine_ValidationComponentInterface)

