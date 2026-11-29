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

    def _jdefine_ModelViewProjection():

        from java.lang.JavaRuntimeStatic import lazy_static


        class ModelViewProjection:
            instance: ModelViewProjection = None


            @staticmethod
            def getInstance() -> ModelViewProjection:
                return ModelViewProjection.instance


            def get(self) -> list[float]:
                from org.allbinary.logic.NullUtil import NullUtil
                return NullUtil.getInstance().NULL_FLOAT_ARRAY
        # from org.allbinary.logic.NullUtil import NullUtil


        def _ModelViewProjection_instance() -> object:
            return ModelViewProjection()

        lazy_static(ModelViewProjection, "instance", _ModelViewProjection_instance)
        return locals()

    jr_module("org.allbinary.graphics.opengles.shader.ModelViewProjection", _jdefine_ModelViewProjection)

