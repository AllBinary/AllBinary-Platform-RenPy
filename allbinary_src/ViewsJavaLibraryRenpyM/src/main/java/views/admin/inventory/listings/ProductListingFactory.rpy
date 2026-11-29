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
# package views.admin.inventory.listings

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in views.admin.inventory.listings:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_ProductListingFactory():



        class ProductListingFactory:


            def __init__(self) -> None:
                pass


            @staticmethod
            def getInstance(searchRequest: SearchRequest) -> ProductListingInterface:
                from views.admin.inventory.listings.ProductListing import ProductListing
                from org.allbinary.logic.communication.log.LogUtil import LogUtil
                from org.allbinary.logic.control.search.SearchRequest import SearchRequest
                from org.allbinary.string.CommonStrings import CommonStrings
                from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
                from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
                logUtil: LogUtil = LogUtil.getInstance()
                try:
                    return ProductListing(searchRequest)
                except Exception as e:
                    if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().FACTORYERROR):
                        commonStrings: CommonStrings = CommonStrings.getInstance()
                        logUtil.put(commonStrings.EXCEPTION, "ProductListingFactory", commonStrings.GET_INSTANCE, e)
                    return None
        # from org.allbinary.logic.communication.log.LogUtil import LogUtil
        # from org.allbinary.logic.control.search.SearchRequest import SearchRequest
        # from org.allbinary.string.CommonStrings import CommonStrings
        # from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        # from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        return locals()

    jr_module("views.admin.inventory.listings.ProductListingFactory", _jdefine_ProductListingFactory)

