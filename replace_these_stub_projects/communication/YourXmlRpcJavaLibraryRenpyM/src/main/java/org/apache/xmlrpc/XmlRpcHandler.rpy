# Generated Code Do Not Modify
# package org.apache.xmlrpc

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.apache.xmlrpc:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_XmlRpcHandler():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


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

