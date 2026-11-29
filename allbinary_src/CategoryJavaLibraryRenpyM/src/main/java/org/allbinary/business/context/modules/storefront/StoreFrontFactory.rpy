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
# package org.allbinary.business.context.modules.storefront

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.business.context.modules.storefront:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_StoreFrontFactory():



        class StoreFrontFactory:


            def __init__(self) -> None:
                pass


            @staticmethod
            def getInstance(storeName: str) -> StoreFront:
                from org.allbinary.data.tables.context.module.storefronts.StoreFrontsEntity import StoreFrontsEntity
                from org.allbinary.data.tables.context.module.storefronts.StoreFrontsEntityFactory import StoreFrontsEntityFactory
                from org.allbinary.logic.communication.log.LogUtil import LogUtil
                from org.allbinary.string.CommonStrings import CommonStrings
                from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
                from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
                logUtil: LogUtil = LogUtil.getInstance()
                try:
                    storeFronts: StoreFrontsEntity = StoreFrontsEntityFactory.getInstance().getStoreFrontsEntityInstance()
                    return storeFronts.getStoreFrontInterface(storeName)
                except Exception as e:
                    commonStrings: CommonStrings = CommonStrings.getInstance()
                    if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().FACTORYERROR):
                        logUtil.put(commonStrings.EXCEPTION, "StoreFrontFactory", commonStrings.GET_INSTANCE, e)
                    return None
        # from org.allbinary.data.tables.context.module.storefronts.StoreFrontsEntity import StoreFrontsEntity
        # from org.allbinary.data.tables.context.module.storefronts.StoreFrontsEntityFactory import StoreFrontsEntityFactory
        # from org.allbinary.logic.communication.log.LogUtil import LogUtil
        # from org.allbinary.string.CommonStrings import CommonStrings
        # from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        # from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        return locals()

    jr_module("org.allbinary.business.context.modules.storefront.StoreFrontFactory", _jdefine_StoreFrontFactory)

