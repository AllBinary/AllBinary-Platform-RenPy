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
# package admin.taghelpers

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in admin.taghelpers:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_AdminConfigurationRequestHelperFactory():

        from admin.taghelpers.TagHelperFactoryInterface import TagHelperFactoryInterface


        class AdminConfigurationRequestHelperFactory(TagHelperFactoryInterface):
            CLASSNAME: str = "admin.taghelpers.AdminConfigurationRequestHelper"
            FACTORYNAME: str = "AdminConfigurationRequestHelperFactory"


            def __init__(self) -> None:
                pass


            # throws LicensingException
            def getInstance(self, hashMap: HashMap, pageContext: PageContext) -> object:
                from admin.taghelpers.HelperFactory import HelperFactory
                from java.util.HashMap import HashMap
                from org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
                return HelperFactory.getInstance(AdminConfigurationRequestHelperFactory.FACTORYNAME, AdminConfigurationRequestHelperFactory.CLASSNAME, hashMap, pageContext)
        # from java.util.HashMap import HashMap
        # from javax.servlet.jsp.PageContext import PageContext
        # from org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
        return locals()

    jr_module("admin.taghelpers.AdminConfigurationRequestHelperFactory", _jdefine_AdminConfigurationRequestHelperFactory)

