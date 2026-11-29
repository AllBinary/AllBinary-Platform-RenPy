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

    def _jdefine_StoreAppClientInformation():

        from java.lang.JavaRuntimeStatic import java_inherited_overloads
        from java.lang.JavaRuntimeStatic import java_bases
        from org.allbinary.thirdparty.store.LongArrayIdentifierInterface import LongArrayIdentifierInterface
        from org.allbinary.logic.system.security.licensing.AbeClientInformation import AbeClientInformation


        @java_inherited_overloads
        class StoreAppClientInformation(*java_bases(AbeClientInformation, LongArrayIdentifierInterface)):
            def _java_defaults(self):
                vars(self).setdefault("longArrayIdentifier", None)

            def _init_fields(self) -> None:
                if "longArrayIdentifier" not in vars(self): self.longArrayIdentifier: list[int] = None


            def __init__(self, name: str, version: str, specialName: str, shortName: str, longArrayIdentifier: list[int]) -> None:
                __class__._java_defaults(self)
                super().__init__(name, version, specialName, shortName)
                __class__._init_fields(self)
                self.longArrayIdentifier = longArrayIdentifier


            def getLongArrayIdentifier(self) -> list[int]:
                return self.longArrayIdentifier
        return locals()

    jr_module("org.allbinary.logic.system.security.licensing.StoreAppClientInformation", _jdefine_StoreAppClientInformation)

