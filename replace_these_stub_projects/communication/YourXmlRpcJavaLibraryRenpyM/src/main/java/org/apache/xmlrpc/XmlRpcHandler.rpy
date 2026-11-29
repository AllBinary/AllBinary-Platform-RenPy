# Generated Code Do Not Modify
# package org.apache.xmlrpc

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.apache.xmlrpc:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_XmlRpcHandler():



        # Java interface
        class XmlRpcHandler:


            # throws Exception
            def execute(self, method: str, params: BasicArrayList) -> object:
                from org.allbinary.util.BasicArrayList import BasicArrayList
                raise NotImplementedError()
        # from org.allbinary.util.BasicArrayList import BasicArrayList
        # from org.allbinary.util.BasicArrayListD import BasicArrayListD
        return locals()

    jr_module("org.apache.xmlrpc.XmlRpcHandler", _jdefine_XmlRpcHandler)

