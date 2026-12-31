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
# package org.allbinary

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_AllBinaryAndroidGameInitializationUtil():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int


        class AllBinaryAndroidGameInitializationUtil:


            @staticmethod
            def init() -> None:
                from org.allbinary.AndroidResources import AndroidResources
                from org.allbinary.business.init.LicenseInitInfoUtil import LicenseInitInfoUtil
                from org.allbinary.data.resource.ResourceUtil import ResourceUtil
                from org.allbinary.logic.system.security.licensing.PartnerIdentifierFileUtil import PartnerIdentifierFileUtil
                resourceUtil: ResourceUtil = ResourceUtil.getInstance()
                androidResources: AndroidResources = AndroidResources.getInstance()
                licenseInitInfoUtil: LicenseInitInfoUtil = LicenseInitInfoUtil.getInstance()
                resourceUtil.addResource(licenseInitInfoUtil.INITFILENAME, int(androidResources.raw.licenseinitdata))
                resourceUtil.addResource(PartnerIdentifierFileUtil.getInstance().FILE_NAME, int(androidResources.raw.partner))
                resourceUtil.addResource(licenseInitInfoUtil.ABOUT, int(androidResources.raw.about))
        # from org.allbinary.business.init.LicenseInitInfoUtil import LicenseInitInfoUtil
        # from org.allbinary.data.resource.ResourceUtil import ResourceUtil
        # from org.allbinary.logic.system.security.licensing.PartnerIdentifierFileUtil import PartnerIdentifierFileUtil
        return locals()

    jr_module("org.allbinary.AllBinaryAndroidGameInitializationUtil", _jdefine_AllBinaryAndroidGameInitializationUtil)

