# 
# AllBinary Open License Version 1 
# Copyright (c) 2022 AllBinary 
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
# package org.allbinary.logic.system.security.licensing

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.logic.system.security.licensing:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_ClientInformationFactory():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


        class ClientInformationFactory:


            def getInstance(self) -> ClientInformation:
                from org.allbinary.logic.system.security.licensing.ClientInformation import ClientInformation
                from org.allbinary.logic.communication.log.LogUtil import LogUtil
                from org.allbinary.logic.string.StringUtil import StringUtil
                from org.allbinary.string.CommonStrings import CommonStrings
                logUtil: LogUtil = LogUtil.getInstance()
                commonStrings: CommonStrings = CommonStrings.getInstance()
                logUtil.putF(commonStrings.NOT_IMPLEMENTED, self, commonStrings.GET_INSTANCE)
                stringUtil: StringUtil = StringUtil.getInstance()
                return ClientInformation(stringUtil.NULL_STRING, stringUtil.NULL_STRING, stringUtil.NULL_STRING, stringUtil.NULL_STRING)
        # from org.allbinary.logic.communication.log.LogUtil import LogUtil
        # from org.allbinary.logic.string.StringUtil import StringUtil
        # from org.allbinary.string.CommonStrings import CommonStrings
        return locals()

    jr_module("org.allbinary.logic.system.security.licensing.ClientInformationFactory", _jdefine_ClientInformationFactory)

