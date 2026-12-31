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
# package org.allbinary.business.advertisement.area

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.business.advertisement.area:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_AdvertisementAreaInterface():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


        # Java interface
        class AdvertisementAreaInterface:


            def getName(self) -> str:
                raise NotImplementedError()


            def getStoreName(self) -> str:
                raise NotImplementedError()


            def getDescription(self) -> str:
                raise NotImplementedError()


            def getConstraints(self) -> AdvertisementAreaConstraintsInterface:
                raise NotImplementedError()


            def getCampaign(self) -> str:
                raise NotImplementedError()


            def setName(self, name: str) -> None:
                raise NotImplementedError()


            def setStoreName(self, storeName: str) -> None:
                raise NotImplementedError()


            def setDescription(self, description: str) -> None:
                raise NotImplementedError()


            def setConstraints(self, advertisementConstraintsInterface: AdvertisementAreaConstraintsInterface) -> None:
                raise NotImplementedError()


            def setCampaign(self, campaign: str) -> None:
                raise NotImplementedError()
        return locals()

    jr_module("org.allbinary.business.advertisement.area.AdvertisementAreaInterface", _jdefine_AdvertisementAreaInterface)

