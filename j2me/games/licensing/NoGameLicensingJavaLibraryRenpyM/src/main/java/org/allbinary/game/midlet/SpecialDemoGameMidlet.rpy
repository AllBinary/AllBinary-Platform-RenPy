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
# package org.allbinary.game.midlet

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.game.midlet:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_SpecialDemoGameMidlet():

        from java.lang.JavaRuntimeStatic import java_inherited_overloads
        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from org.allbinary.game.midlet.DemoGameMidlet import DemoGameMidlet


        @java_inherited_overloads
        class SpecialDemoGameMidlet(DemoGameMidlet):


            def __init__(self, clientInformationFactory: ClientInformationFactory, licenseLoadingType: LicenseLoadingType, demoSetupFactory: LicensedDemoSetupFactory, licenseCheckRunnableFactory: LicenseCheckRunnableFactory) -> None:
                from org.allbinary.logic.system.security.licensing.ClientInformationFactory import ClientInformationFactory
                super().__init__(clientInformationFactory)


            def initView(self) -> None:
                pass


            def preInit(self) -> None:
                from org.allbinary.logic.system.security.licensing.LicenseServerInitFileUtil import LicenseServerInitFileUtil
                LicenseServerInitFileUtil().init()
        # from org.allbinary.logic.system.security.licensing.ClientInformationFactory import ClientInformationFactory
        # from org.allbinary.logic.system.security.licensing.LicenseServerInitFileUtil import LicenseServerInitFileUtil
        return locals()

    jr_module("org.allbinary.game.midlet.SpecialDemoGameMidlet", _jdefine_SpecialDemoGameMidlet)

