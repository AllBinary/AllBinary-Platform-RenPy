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
# package org.allbinary.logic.visual.transform.data

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.logic.visual.transform.data:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_TransformDocumentInterface():



        # Java interface
        class TransformDocumentInterface:


            def getBaseNode(self) -> Node:
                from org.w3c.dom.Node import Node
                raise NotImplementedError()


            def getDoc(self) -> Document:
                from org.w3c.dom.Document import Document
                raise NotImplementedError()
        # from org.w3c.dom.Document import Document
        # from org.w3c.dom.Node import Node
        return locals()

    jr_module("org.allbinary.logic.visual.transform.data.TransformDocumentInterface", _jdefine_TransformDocumentInterface)

