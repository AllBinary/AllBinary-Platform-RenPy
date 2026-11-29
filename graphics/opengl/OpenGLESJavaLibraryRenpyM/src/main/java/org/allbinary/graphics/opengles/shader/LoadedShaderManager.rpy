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

    def _jdefine_LoadedShaderManager():

        from java.lang.JavaRuntimeStatic import lazy_static


        class LoadedShaderManager:
            instance: ShaderManager = None


            @staticmethod
            def getInstance() -> ShaderManager:
                return LoadedShaderManager.instance


        def _LoadedShaderManager_instance() -> object:
            from org.allbinary.graphics.opengles.shader.ShaderManager import ShaderManager
            return ShaderManager(-1, -1)

        lazy_static(LoadedShaderManager, "instance", _LoadedShaderManager_instance)
        return locals()

    jr_module("org.allbinary.graphics.opengles.shader.LoadedShaderManager", _jdefine_LoadedShaderManager)

