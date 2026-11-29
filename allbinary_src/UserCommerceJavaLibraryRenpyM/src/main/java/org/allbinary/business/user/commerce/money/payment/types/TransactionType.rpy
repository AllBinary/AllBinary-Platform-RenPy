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
# package org.allbinary.business.user.commerce.money.payment.types

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.business.user.commerce.money.payment.types:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_TransactionType():



        class TransactionType:

            def _init_fields(self) -> None:
                if "name" not in vars(self): self.name: str = None


            def __init__(self, name: str) -> None:
                __class__._init_fields(self)
                self.name = name


            def isEqual(self, transactionType: TransactionType) -> bool:
                if ((str(self) > str(transactionType)) - (str(self) < str(transactionType))) == 0:
                    return True
                else:
                    return False


            def toString(self) -> str:
                return self.name

            def __str__(self) -> str:
                return self.toString()
        return locals()

    jr_module("org.allbinary.business.user.commerce.money.payment.types.TransactionType", _jdefine_TransactionType)

