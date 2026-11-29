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
# package org.allbinary.business.context.modules.storefront.statistics.users

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.business.context.modules.storefront.statistics.users:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_StoreFrontUsersStatisticsInterface():

        from java.lang.JavaRuntimeStatic import java_inherited_overloads
        from org.allbinary.data.tables.TableMappingInterface import TableMappingInterface


        #import org.allbinary.business.user.commerce.money.Money;
        # Java interface
        @java_inherited_overloads
        class StoreFrontUsersStatisticsInterface(TableMappingInterface):


            def getNumberOfUsers(self) -> int:
                raise NotImplementedError()


            def getNumberOfUsersByRole(self, role: str) -> int:
                raise NotImplementedError()
        return locals()

    jr_module("org.allbinary.business.context.modules.storefront.statistics.users.StoreFrontUsersStatisticsInterface", _jdefine_StoreFrontUsersStatisticsInterface)

