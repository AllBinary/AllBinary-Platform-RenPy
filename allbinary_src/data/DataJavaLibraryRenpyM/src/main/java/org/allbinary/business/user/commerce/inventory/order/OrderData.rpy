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
# package org.allbinary.business.user.commerce.inventory.order

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.business.user.commerce.inventory.order:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_OrderData():



        class OrderData:
            ORDERS: str = "ORDERS"
            ORDER: str = "ORDER"
            ID: str = "ORDER_ID"
            CUSTOMERCOMMENT: str = "ORDER_CUSTOMER_COMMENT"
            CUSTOMERCANCELCOMMENT: str = "ORDER_CUSTOMER_CANCEL_COMMENT"
            STORECOMMENT: str = "ORDER_STORE_COMMENT"
            STORECANCELCOMMENT: str = "ORDER_STORE_CANCEL_COMMENT"
        return locals()

    jr_module("org.allbinary.business.user.commerce.inventory.order.OrderData", _jdefine_OrderData)

