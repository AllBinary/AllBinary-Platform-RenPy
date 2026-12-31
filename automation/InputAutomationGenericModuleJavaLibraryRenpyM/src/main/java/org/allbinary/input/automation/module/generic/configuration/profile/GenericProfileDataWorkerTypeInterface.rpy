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
# package org.allbinary.input.automation.module.generic.configuration.profile

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.input.automation.module.generic.configuration.profile:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_GenericProfileDataWorkerTypeInterface():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


        # Java interface
        class GenericProfileDataWorkerTypeInterface:


            def getName(self) -> str:
                raise NotImplementedError()


            def setName(self, name: str) -> None:
                raise NotImplementedError()


            def toString(self) -> str:
                raise NotImplementedError()

            def __str__(self) -> str:
                return self.toString()


            # throws Exception
            def toXmlNode(self, document: Document) -> Node:
                from org.w3c.dom.Document import Document
                from org.w3c.dom.Node import Node
                raise NotImplementedError()
        # from org.w3c.dom.Document import Document
        # from org.w3c.dom.Node import Node
        return locals()

    jr_module("org.allbinary.input.automation.module.generic.configuration.profile.GenericProfileDataWorkerTypeInterface", _jdefine_GenericProfileDataWorkerTypeInterface)

