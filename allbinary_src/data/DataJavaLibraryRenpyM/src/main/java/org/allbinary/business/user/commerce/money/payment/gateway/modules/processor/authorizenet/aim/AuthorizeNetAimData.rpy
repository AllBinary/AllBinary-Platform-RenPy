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
# package org.allbinary.business.user.commerce.money.payment.gateway.modules.processor.authorizenet.aim

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.business.user.commerce.money.payment.gateway.modules.processor.authorizenet.aim:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_AuthorizeNetAimData():



        class AuthorizeNetAimData:
            X_DELIM_DATA: str = "x_delim_data"
            X_DELIM_CHAR: str = "x_delim_char"
            X_ENCAP_CHAR: str = "x_encap_char"
            X_AUTHENTICATION_INDICATOR: str = "x_authentication_indicator"
            X_CARDHOLDER_AUTHENTICATION_VALUE: str = "x_cardholder_authentication_value"
            X_DRIVERS_LICENSE_NUM: str = "x_drivers_license_num"
            X_DRIVERS_LICENSE_STATE: str = "x_drivers_license_state"
            X_DRIVERS_LICENSE_DOB: str = "x_drivers_license_dob"


            def __init__(self) -> None:
                pass
        return locals()

    jr_module("org.allbinary.business.user.commerce.money.payment.gateway.modules.processor.authorizenet.aim.AuthorizeNetAimData", _jdefine_AuthorizeNetAimData)

