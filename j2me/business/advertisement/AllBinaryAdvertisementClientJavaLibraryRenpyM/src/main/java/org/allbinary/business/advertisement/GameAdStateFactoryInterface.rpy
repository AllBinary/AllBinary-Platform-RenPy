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
# package org.allbinary.business.advertisement

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.business.advertisement:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_GameAdStateFactoryInterface():



        # Java interface
        class GameAdStateFactoryInterface:


            # throws Exception
            def getInstanceForApp(self, softwareInformation: SoftwareInformation) -> GameAdStateBase:
                from org.allbinary.logic.system.SoftwareInformation import SoftwareInformation
                raise NotImplementedError()
        # from org.allbinary.logic.system.SoftwareInformation import SoftwareInformation
        return locals()

    jr_module("org.allbinary.business.advertisement.GameAdStateFactoryInterface", _jdefine_GameAdStateFactoryInterface)

