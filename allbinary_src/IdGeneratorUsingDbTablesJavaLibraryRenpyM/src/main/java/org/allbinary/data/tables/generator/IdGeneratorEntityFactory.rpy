# 
# AllBinary Open License Version 1 
# Copyright (c) 2002 AllBinary 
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
# package org.allbinary.data.tables.generator

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.data.tables.generator:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_IdGeneratorEntityFactory():



        class IdGeneratorEntityFactory:


            def __init__(self) -> None:
                pass


            @staticmethod
            def getInstance() -> IdGeneratorEntityInterface:
                from org.allbinary.data.tables.generator.IdGeneratorEntity import IdGeneratorEntity
                from org.allbinary.logic.communication.log.LogUtil import LogUtil
                from org.allbinary.string.CommonStrings import CommonStrings
                try:
                    return IdGeneratorEntity()
                except Exception as e:
                    logUtil: LogUtil = LogUtil.getInstance()
                    commonStrings: CommonStrings = CommonStrings.getInstance()
                    logUtil.put(commonStrings.EXCEPTION, "ServerLicenseRequestEntityFactory", commonStrings.GET_INSTANCE, e)
                    return None
        # from org.allbinary.logic.communication.log.LogUtil import LogUtil
        # from org.allbinary.string.CommonStrings import CommonStrings
        return locals()

    jr_module("org.allbinary.data.tables.generator.IdGeneratorEntityFactory", _jdefine_IdGeneratorEntityFactory)

