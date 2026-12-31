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
# package org.allbinary.data.tables.advertisement.campaign.internal

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.data.tables.advertisement.campaign.internal:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_AdvertisementCampaignInternalEntityFactory():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


        class AdvertisementCampaignInternalEntityFactory:
            CLASSNAME: str = "org.allbinary.data.tables.AdvertisementCampaignEntity"


            def __init__(self) -> None:
                pass


            @staticmethod
            def getInstance() -> AdvertisementCampaignInternalEntityInterface:
                from org.allbinary.data.tables.advertisement.campaign.internal.AdvertisementCampaignInternalEntity import AdvertisementCampaignInternalEntity
                from org.allbinary.logic.communication.log.LogUtil import LogUtil
                from org.allbinary.string.CommonStrings import CommonStrings
                from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
                from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
                logUtil: LogUtil = LogUtil.getInstance()
                try:
                    return AdvertisementCampaignInternalEntity()
                except Exception as e:
                    if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().ENTITYFACTORYERROR):
                        commonStrings: CommonStrings = CommonStrings.getInstance()
                        logUtil.put(commonStrings.EXCEPTION, "AdvertisementCampaignEntityFactory", commonStrings.GET_INSTANCE, e)
                    return None
        # from org.allbinary.logic.communication.log.LogUtil import LogUtil
        # from org.allbinary.string.CommonStrings import CommonStrings
        # from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        # from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        return locals()

    jr_module("org.allbinary.data.tables.advertisement.campaign.internal.AdvertisementCampaignInternalEntityFactory", _jdefine_AdvertisementCampaignInternalEntityFactory)

