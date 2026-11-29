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

    def _jdefine_AppletUtil():



        #import org.allbinary.logic.communication.log.PreLogUtil;
        class AppletUtil:
            applet: bool = False


            def __init__(self) -> None:
                pass


            @staticmethod
            def setApplet() -> None:
                AppletUtil.applet = True


            @staticmethod
            def isAppletLoader(anyType: object) -> bool:
                return AppletUtil.applet
        return locals()

    jr_module("org.allbinary.AppletUtil", _jdefine_AppletUtil)

