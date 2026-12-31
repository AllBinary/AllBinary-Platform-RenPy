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
# package org.allbinary.logic.system.security.licensing

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.logic.system.security.licensing:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_ThirdPartyInApplicationPurchase():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from org.allbinary.logic.system.security.licensing.ThirdPartyInApplicationPurchaseInterface import ThirdPartyInApplicationPurchaseInterface


        class ThirdPartyInApplicationPurchase(ThirdPartyInApplicationPurchaseInterface):


            def isPurchased(self, lockableFeature: LockableFeature) -> bool:
                return False


            def onCreate(self, anyType: object, stateObject: object) -> None:
                pass


            def onDestroy(self) -> None:
                pass


            def onStart(self) -> None:
                pass


            def onActivityResult(self, requestCode: int, resultCode: int, dataObject: object) -> None:
                pass


            def onSaveInstanceState(self, anyType: object) -> None:
                pass


            def onStop(self) -> None:
                pass


            def requestPurchase(self, lockableFeature: LockableFeature) -> None:
                pass


            def requestReceipts(self) -> None:
                pass


            def add(self, lockableFeature: LockableFeature) -> None:
                pass


            def getUserName(self) -> str:
                from org.allbinary.logic.string.StringUtil import StringUtil
                return StringUtil.getInstance().EMPTY_STRING


            def isEnabled(self) -> bool:
                return False


            def requestProducts(self) -> None:
                pass
        # from org.allbinary.logic.string.StringUtil import StringUtil
        return locals()

    jr_module("org.allbinary.logic.system.security.licensing.ThirdPartyInApplicationPurchase", _jdefine_ThirdPartyInApplicationPurchase)

