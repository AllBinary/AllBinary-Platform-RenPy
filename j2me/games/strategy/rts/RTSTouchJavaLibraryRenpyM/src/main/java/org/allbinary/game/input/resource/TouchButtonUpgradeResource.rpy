# 
# AllBinary Open License Version 1 
# Copyright (c) 2007 AllBinary 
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
# package org.allbinary.game.input.resource

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.game.input.resource:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_TouchButtonUpgradeResource():

        from java.lang.JavaRuntimeStatic import java_inherited_overloads
        from java.lang.JavaRuntimeStatic import lazy_static
        from org.allbinary.input.motion.button.TouchButtonResource import TouchButtonResource


        @java_inherited_overloads
        class TouchButtonUpgradeResource(TouchButtonResource):
            instance: TouchButtonResource = None


            @staticmethod
            def getInstance() -> TouchButtonResource:
                return TouchButtonUpgradeResource.instance


            def __init__(self) -> None:
                super().__init__("/touch_button_upgrade_64_by_64.png", "/touch_button_upgrade_hint_64_by_64.png")


        def _TouchButtonUpgradeResource_instance() -> object:
            return TouchButtonUpgradeResource()

        lazy_static(TouchButtonUpgradeResource, "instance", _TouchButtonUpgradeResource_instance)
        return locals()

    jr_module("org.allbinary.game.input.resource.TouchButtonUpgradeResource", _jdefine_TouchButtonUpgradeResource)

