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
# package org.allbinary.business.user.address

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.business.user.address:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_BillingAddressData():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


        class BillingAddressData:
            MAX: int = 255
            MIN: int = 0
            MULTIPLE: str = "BILLINGADDRESSES"
            STATES: str = "BILLINGADDRESS_STATES"
            SETTOSHIPPINGADDRESS: str = "Set To Shipping Address"
            SELECT: str = "Select Billing Address"
            SETTOSHIPPINGADDRESSNAME: str = "SETTOSHIPPINGADDRESS"
            BILLINGADDRESSES: str = "BILLINGADDRESSES"
            BILLINGADDRESS: str = "BILLINGADDRESS"
            ID: str = "BILLINGADDRESS_ID"
            ADDRESS: str = "BILLINGADDRESS_ADDRESS"
            NAME: str = "BILLINGADDRESS_NAME"
            STREET: str = "BILLINGADDRESS_STREET"
            CITY: str = "BILLINGADDRESS_CITY"
            STATE: str = "BILLINGADDRESS_STATE"
            CODE: str = "BILLINGADDRESS_CODE"
            COUNTRY: str = "BILLINGADDRESS_COUNTRY"


            def __init__(self) -> None:
                pass
        return locals()

    jr_module("org.allbinary.business.user.address.BillingAddressData", _jdefine_BillingAddressData)

