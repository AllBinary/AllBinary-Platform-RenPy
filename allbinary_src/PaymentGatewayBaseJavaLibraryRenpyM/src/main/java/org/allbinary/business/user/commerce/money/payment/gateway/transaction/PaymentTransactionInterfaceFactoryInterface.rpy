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
# package org.allbinary.business.user.commerce.money.payment.gateway.transaction

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.business.user.commerce.money.payment.gateway.transaction:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_PaymentTransactionInterfaceFactoryInterface():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


        # Java interface
        class PaymentTransactionInterfaceFactoryInterface:


            # throws Exception
            def getInstance(self, orderHistory: OrderHistory) -> PaymentTransactionInterface:
                from org.allbinary.business.user.commerce.inventory.order.OrderHistory import OrderHistory
                raise NotImplementedError()


            # throws Exception
            def getSaleTransaction(self, tenderType: TenderType) -> PaymentTransactionInterface:
                from org.allbinary.business.user.commerce.money.payment.types.TenderType import TenderType
                raise NotImplementedError()


            # throws Exception
            def getCreditTransaction(self, tenderType: TenderType) -> PaymentTransactionInterface:
                from org.allbinary.business.user.commerce.money.payment.types.TenderType import TenderType
                raise NotImplementedError()


            # throws Exception
            def getAuthorizationTransaction(self, tenderType: TenderType) -> PaymentTransactionInterface:
                from org.allbinary.business.user.commerce.money.payment.types.TenderType import TenderType
                raise NotImplementedError()


            # throws Exception
            def getCaptureDelayedTransaction(self, tenderType: TenderType) -> PaymentTransactionInterface:
                from org.allbinary.business.user.commerce.money.payment.types.TenderType import TenderType
                raise NotImplementedError()


            # throws Exception
            def getVoidTransaction(self, tenderType: TenderType) -> PaymentTransactionInterface:
                from org.allbinary.business.user.commerce.money.payment.types.TenderType import TenderType
                raise NotImplementedError()


            # throws Exception
            def getInquiryTransaction(self, tenderType: TenderType) -> PaymentTransactionInterface:
                from org.allbinary.business.user.commerce.money.payment.types.TenderType import TenderType
                raise NotImplementedError()
        # from org.allbinary.business.user.commerce.inventory.order.OrderHistory import OrderHistory
        # from org.allbinary.business.user.commerce.money.payment.types.TenderType import TenderType
        return locals()

    jr_module("org.allbinary.business.user.commerce.money.payment.gateway.transaction.PaymentTransactionInterfaceFactoryInterface", _jdefine_PaymentTransactionInterfaceFactoryInterface)

