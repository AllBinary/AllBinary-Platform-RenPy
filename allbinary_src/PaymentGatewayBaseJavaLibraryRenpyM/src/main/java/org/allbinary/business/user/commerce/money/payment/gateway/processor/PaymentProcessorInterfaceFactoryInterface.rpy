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
# package org.allbinary.business.user.commerce.money.payment.gateway.processor

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.business.user.commerce.money.payment.gateway.processor:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_PaymentProcessorInterfaceFactoryInterface():



        # Java interface
        class PaymentProcessorInterfaceFactoryInterface:


            # throws Exception
            def getInstance(self, transformInfoInterface: TransformInfoInterface, paymentTransactionInterface: PaymentTransactionInterface) -> PaymentProcessorInterface:
                from org.allbinary.business.user.commerce.money.payment.gateway.transaction.PaymentTransactionInterface import PaymentTransactionInterface
                from org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
                raise NotImplementedError()
        # from org.allbinary.business.user.commerce.money.payment.gateway.transaction.PaymentTransactionInterface import PaymentTransactionInterface
        # from org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        return locals()

    jr_module("org.allbinary.business.user.commerce.money.payment.gateway.processor.PaymentProcessorInterfaceFactoryInterface", _jdefine_PaymentProcessorInterfaceFactoryInterface)

