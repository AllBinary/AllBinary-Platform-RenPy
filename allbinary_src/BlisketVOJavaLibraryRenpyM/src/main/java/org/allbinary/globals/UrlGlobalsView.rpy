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
# package org.allbinary.globals

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.globals:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_UrlGlobalsView():

        from org.allbinary.data.tree.dom.DomNodeInterface import DomNodeInterface


        class UrlGlobalsView(DomNodeInterface):


            def __init__(self) -> None:
                pass


            # throws Exception
            def toXmlNode(self, document: Document) -> Node:
                from org.allbinary.globals.UrlGlobalsData import UrlGlobalsData
                from org.allbinary.globals.URLGLOBALS import URLGLOBALS
                from org.allbinary.globals.UrlGlobalsData import UrlGlobalsData
                from java.util.HashMap import HashMap
                from org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
                from org.allbinary.logic.StdUtil import StdUtil
                from org.w3c.dom.Document import Document
                from org.w3c.dom.Node import Node
                hashMap: HashMap = StdUtil.getInstance().createHashMap()
                hashMap.put(UrlGlobalsData.WEBAPPPATH, URLGLOBALS.getWebappPath())
                node: Node = ModDomHelper.createNameValueNodes(document, UrlGlobalsData.NAME, hashMap)
                return node
        # from java.util.HashMap import HashMap
        # from org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
        # from org.allbinary.logic.StdUtil import StdUtil
        # from org.w3c.dom.Document import Document
        # from org.w3c.dom.Node import Node
        return locals()

    jr_module("org.allbinary.globals.UrlGlobalsView", _jdefine_UrlGlobalsView)

