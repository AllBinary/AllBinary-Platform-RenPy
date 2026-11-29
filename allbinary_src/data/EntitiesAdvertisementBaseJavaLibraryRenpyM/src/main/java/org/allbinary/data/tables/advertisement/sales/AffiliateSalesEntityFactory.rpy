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
# package org.allbinary.data.tables.advertisement.sales

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.data.tables.advertisement.sales:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_AffiliateSalesEntityFactory():



        class AffiliateSalesEntityFactory:
            CLASSNAME: str = "org.allbinary.data.tables.AffiliatesSalesEntity"


            def __init__(self) -> None:
                pass


            @staticmethod
            def getInstance() -> AffiliateSalesEntityInterface:
                from org.allbinary.data.tables.advertisement.sales.AffiliateSalesEntity import AffiliateSalesEntity
                from org.allbinary.logic.communication.log.LogUtil import LogUtil
                from org.allbinary.string.CommonStrings import CommonStrings
                from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
                from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
                logUtil: LogUtil = LogUtil.getInstance()
                try:
                    return AffiliateSalesEntity()
                except Exception as e:
                    if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().ENTITYFACTORYERROR):
                        commonStrings: CommonStrings = CommonStrings.getInstance()
                        logUtil.put(commonStrings.EXCEPTION, "AffiliateEntityFactory", commonStrings.GET_INSTANCE, e)
                    return None
        # from org.allbinary.logic.communication.log.LogUtil import LogUtil
        # from org.allbinary.string.CommonStrings import CommonStrings
        # from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        # from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        return locals()

    jr_module("org.allbinary.data.tables.advertisement.sales.AffiliateSalesEntityFactory", _jdefine_AffiliateSalesEntityFactory)

