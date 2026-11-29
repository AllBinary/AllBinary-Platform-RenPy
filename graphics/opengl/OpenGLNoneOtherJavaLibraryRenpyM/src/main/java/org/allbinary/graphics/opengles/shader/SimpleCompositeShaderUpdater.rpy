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
# package org.allbinary.graphics.opengles.shader

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.graphics.opengles.shader:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_SimpleCompositeShaderUpdater():

        from java.lang.JavaRuntimeStatic import java_inherited_overloads
        from org.allbinary.graphics.opengles.shader.CompositeShaderUpdater import CompositeShaderUpdater


        @java_inherited_overloads
        class SimpleCompositeShaderUpdater(CompositeShaderUpdater):


            def __init__(self, uniformBlockArray: list[str], uniformArray: list[str], attributeArray: list[str], attributeHandleArray: list[int]) -> None:
                super().__init__(uniformBlockArray, uniformArray, attributeArray, attributeHandleArray)
        return locals()

    jr_module("org.allbinary.graphics.opengles.shader.SimpleCompositeShaderUpdater", _jdefine_SimpleCompositeShaderUpdater)

