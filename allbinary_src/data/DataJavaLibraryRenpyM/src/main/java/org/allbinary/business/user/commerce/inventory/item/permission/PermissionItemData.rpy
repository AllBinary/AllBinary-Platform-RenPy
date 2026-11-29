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
# package org.allbinary.business.user.commerce.inventory.item.permission

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.business.user.commerce.inventory.item.permission:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_PermissionItemData():



        class PermissionItemData:
            WHO: str = "PERMISSIONSITEM_WHO"
            WHAT: str = "PERMISSIONSITEM_WHAT"
            TYPE: str = "PERMISSIONSITEM_TYPE"
            START_TIME: str = "PERMISSIONSITEM_START_TIME"
            END_TIME: str = "PERMISSIONSITEM_END_TIME"
            REMOTE_ADDR: str = "PERMISSIONSITEM_REMOTE_ADDR"
        return locals()

    jr_module("org.allbinary.business.user.commerce.inventory.item.permission.PermissionItemData", _jdefine_PermissionItemData)

