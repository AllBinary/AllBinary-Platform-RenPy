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
# package org.allbinary.business.user.commerce.money.payment.gateway.modules.gateway

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.business.user.commerce.money.payment.gateway.modules.gateway:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_PaymentGatewayDomNodeFactoryInterface():



        # Java interface
        class PaymentGatewayDomNodeFactoryInterface:


            def getInstance(self, paymentGatewayInterface: PaymentGatewayInterface) -> DomNodeInterface:
                from org.allbinary.business.user.commerce.money.payment.gateway.PaymentGatewayInterface import PaymentGatewayInterface
                from org.allbinary.data.tree.dom.DomNodeInterface import DomNodeInterface
                raise NotImplementedError()
        # from org.allbinary.business.user.commerce.money.payment.gateway.PaymentGatewayInterface import PaymentGatewayInterface
        # from org.allbinary.data.tree.dom.DomNodeInterface import DomNodeInterface
        return locals()

    jr_module("org.allbinary.business.user.commerce.money.payment.gateway.modules.gateway.PaymentGatewayDomNodeFactoryInterface", _jdefine_PaymentGatewayDomNodeFactoryInterface)

