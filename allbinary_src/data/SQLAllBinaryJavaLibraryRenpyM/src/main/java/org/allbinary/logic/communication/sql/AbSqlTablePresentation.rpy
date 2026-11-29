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
# package org.allbinary.logic.communication.sql

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.logic.communication.sql:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_AbSqlTablePresentation():

        from java.lang.JavaRuntimeStatic import java_inherited_overloads
        from org.allbinary.logic.communication.sql.AbSqlBasic import AbSqlBasic


        @java_inherited_overloads
        class AbSqlTablePresentation(AbSqlBasic):


            def __init__(self, databaseConnectionInfoInterface: DbConnectionInfo) -> None:
                from org.allbinary.business.init.db.DbConnectionInfo import DbConnectionInfo
                super().__init__(databaseConnectionInfoInterface)
        # from org.allbinary.business.init.db.DbConnectionInfo import DbConnectionInfo
        return locals()

    jr_module("org.allbinary.logic.communication.sql.AbSqlTablePresentation", _jdefine_AbSqlTablePresentation)

