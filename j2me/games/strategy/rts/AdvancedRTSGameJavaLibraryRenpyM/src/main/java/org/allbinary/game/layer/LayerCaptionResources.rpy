# 
# AllBinary Open License Version 1 
# Copyright (c) 2002 AllBinary 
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
# package org.allbinary.game.layer

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.game.layer:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_LayerCaptionResources():

        from java.lang.JavaRuntimeStatic import lazy_static


        class LayerCaptionResources:
            instance: LayerCaptionResources = None

            def _init_fields(self) -> None:
                self.RESOURCE: str = "/unit_message_bubbled_box.png"


            @staticmethod
            def getInstance() -> LayerCaptionResources:
                return LayerCaptionResources.instance


            def __init__(self) -> None:
                __class__._init_fields(self)


        def _LayerCaptionResources_instance() -> object:
            return LayerCaptionResources()

        lazy_static(LayerCaptionResources, "instance", _LayerCaptionResources_instance)
        return locals()

    jr_module("org.allbinary.game.layer.LayerCaptionResources", _jdefine_LayerCaptionResources)

