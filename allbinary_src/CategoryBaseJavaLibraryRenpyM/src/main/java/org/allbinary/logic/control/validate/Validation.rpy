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
# package org.allbinary.logic.control.validate

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.logic.control.validate:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_Validation():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from org.allbinary.logic.control.validate.ValidationInterface import ValidationInterface


        class Validation(ValidationInterface):

            def _init_fields(self) -> None:
                from org.allbinary.string.CommonStrings import CommonStrings
                self.commonStrings: CommonStrings = CommonStrings.getInstance()

            def __init__(self) -> None:
                __class__._init_fields(self)


            # throws Exception
            def isValid(self) -> bool:
                raise RuntimeError()


            # throws Exception
            def toValidationInfoNode(self, document: Document) -> Node:
                from org.w3c.dom.Document import Document
                from org.w3c.dom.Node import Node
                raise RuntimeError()


            # throws Exception
            def toValidationInfoDoc(self) -> Document:
                from org.w3c.dom.Document import Document
                raise RuntimeError()


            # throws Exception
            def validationInfo(self) -> str:
                raise RuntimeError()
        # from org.allbinary.string.CommonStrings import CommonStrings
        # from org.w3c.dom.Document import Document
        # from org.w3c.dom.Node import Node
        return locals()

    jr_module("org.allbinary.logic.control.validate.Validation", _jdefine_Validation)

