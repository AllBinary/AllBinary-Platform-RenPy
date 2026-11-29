# 
# AllBinary Open License Version 1 
# Copyright (c) 2025 AllBinary 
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

    def _jdefine_LockedUtilInterface():



        # Java interface
        class LockedUtilInterface:


            def isLocked(self) -> bool:
                raise NotImplementedError()


            def isLockedFeature(self, lockableFeatrue: LockableFeature) -> bool:
                raise NotImplementedError()
        return locals()

    jr_module("org.allbinary.logic.system.security.licensing.LockedUtilInterface", _jdefine_LockedUtilInterface)

