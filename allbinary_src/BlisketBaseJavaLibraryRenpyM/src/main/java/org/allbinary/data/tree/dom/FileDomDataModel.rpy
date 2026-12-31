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
# package org.allbinary.data.tree.dom

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.data.tree.dom:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_FileDomDataModel():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from org.allbinary.data.tree.dom.DomNodeInterface import DomNodeInterface


        class FileDomDataModel(DomNodeInterface):

            def _init_fields(self) -> None:
                if "file" not in vars(self): self.file: AbFile = None


            def __init__(self, file: AbFile) -> None:
                from org.allbinary.logic.io.file.AbFile import AbFile
                __class__._init_fields(self)
                self.file = file


            # throws Exception
            def toXmlNode(self, document: Document) -> Node:
                from org.allbinary.data.tree.dom.FileTableMapping import FileTableMapping
                from org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
                from java.util.HashMap import HashMap
                from org.allbinary.data.tables.TableMappingInterface import TableMappingInterface
                from org.w3c.dom.Document import Document
                from org.w3c.dom.Node import Node
                tableMappingInterface: TableMappingInterface = FileTableMapping(self.file)
                hashMap: HashMap = tableMappingInterface.toHashMap()
                return getattr(ModDomHelper, "createNodeWithValueNodes_j3_1", ModDomHelper.createNodeWithValueNodes)(document, "file", hashMap)
        # from java.util.HashMap import HashMap
        # from org.allbinary.data.tables.TableMappingInterface import TableMappingInterface
        # from org.allbinary.logic.io.file.AbFile import AbFile
        # from org.w3c.dom.Document import Document
        # from org.w3c.dom.Node import Node
        return locals()

    jr_module("org.allbinary.data.tree.dom.FileDomDataModel", _jdefine_FileDomDataModel)

