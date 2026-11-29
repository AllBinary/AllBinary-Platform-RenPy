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
# package org.allbinary.init

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.init:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_NoLicense():

        from java.lang.ClassLoader import ClassLoader


        class NoLicense:


            def __init__(self) -> None:
                pass


            # throws Exception
            @staticmethod
            def init(classLoader: ClassLoader, pathString: str) -> None:
                from org.allbinary.globals.Globals import Globals
                Globals.init(classLoader, pathString)
        # from org.allbinary.globals.Globals import Globals
        return locals()

    jr_module("org.allbinary.init.NoLicense", _jdefine_NoLicense)

