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

    def _jdefine_ShaderManagerFactory():

        from java.lang.JavaRuntimeStatic import lazy_static


        class ShaderManagerFactory:
            instance: ShaderManagerFactory = None


            @staticmethod
            def getInstance() -> ShaderManagerFactory:
                return ShaderManagerFactory.instance


            def create(self) -> ShaderManager:
                from org.allbinary.graphics.opengles.shader.ShaderManager import ShaderManager
                return ShaderManager.getInstance()


        def _ShaderManagerFactory_instance() -> object:
            return ShaderManagerFactory()

        lazy_static(ShaderManagerFactory, "instance", _ShaderManagerFactory_instance)
        return locals()

    jr_module("org.allbinary.graphics.opengles.shader.ShaderManagerFactory", _jdefine_ShaderManagerFactory)

