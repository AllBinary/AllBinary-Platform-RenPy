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
# package org.allbinary.util

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.util:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_BasicArrayListD():

        from java.lang.JavaRuntimeStatic import java_inherited_overloads
        from org.allbinary.util.BasicArrayListS import BasicArrayListS


        @java_inherited_overloads
        class BasicArrayListD(BasicArrayListS):


            def __init__(self) -> None:
                from jsinterop.annotations.JsConstructor import JsConstructor
                super().__init__(7)
        # from jsinterop.annotations.JsType import JsType
        # from jsinterop.annotations.JsConstructor import JsConstructor
        return locals()

    jr_module("org.allbinary.util.BasicArrayListD", _jdefine_BasicArrayListD)

