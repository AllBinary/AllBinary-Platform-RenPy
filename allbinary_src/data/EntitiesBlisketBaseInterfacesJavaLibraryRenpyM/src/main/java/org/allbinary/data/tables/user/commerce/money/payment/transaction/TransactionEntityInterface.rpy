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
# package org.allbinary.data.tables.user.commerce.money.payment.transaction

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.data.tables.user.commerce.money.payment.transaction:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_TransactionEntityInterface():

        from java.lang.JavaRuntimeStatic import java_inherited_overloads
        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from org.allbinary.data.tables.BasicDataTableInterface import BasicDataTableInterface


        # Java interface
        @java_inherited_overloads
        class TransactionEntityInterface(BasicDataTableInterface):


            def remove(self, userName: str, orderNumber: str) -> None:
                raise NotImplementedError()


            def add(self, userName: str, orderNumber: str, paymentTransactionInterface: PaymentTransactionInterface) -> None:
                from org.allbinary.business.user.commerce.money.payment.gateway.transaction.PaymentTransactionInterface import PaymentTransactionInterface
                raise NotImplementedError()
        # from org.allbinary.business.user.commerce.money.payment.gateway.transaction.PaymentTransactionInterface import PaymentTransactionInterface
        return locals()

    jr_module("org.allbinary.data.tables.user.commerce.money.payment.transaction.TransactionEntityInterface", _jdefine_TransactionEntityInterface)

