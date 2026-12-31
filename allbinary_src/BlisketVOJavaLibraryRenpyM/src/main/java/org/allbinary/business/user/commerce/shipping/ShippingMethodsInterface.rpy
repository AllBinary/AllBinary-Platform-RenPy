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
# package org.allbinary.business.user.commerce.shipping

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.business.user.commerce.shipping:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_ShippingMethodsInterface():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


        # Java interface
        class ShippingMethodsInterface:


            def get(self) -> BasicArrayList:
                from org.allbinary.util.BasicArrayList import BasicArrayList
                raise NotImplementedError()


            # throws Exception
            def getShippingInterface(self, name: str) -> ShippingInterface:
                from org.allbinary.business.user.commerce.shipping.modules.ShippingInterface import ShippingInterface
                raise NotImplementedError()


            # throws Exception
            def getDefault(self) -> ShippingInterface:
                from org.allbinary.business.user.commerce.shipping.modules.ShippingInterface import ShippingInterface
                raise NotImplementedError()
        # from org.allbinary.util.BasicArrayList import BasicArrayList
        # from org.allbinary.util.BasicArrayListD import BasicArrayListD
        # from org.allbinary.business.user.commerce.shipping.modules.ShippingInterface import ShippingInterface
        return locals()

    jr_module("org.allbinary.business.user.commerce.shipping.ShippingMethodsInterface", _jdefine_ShippingMethodsInterface)

