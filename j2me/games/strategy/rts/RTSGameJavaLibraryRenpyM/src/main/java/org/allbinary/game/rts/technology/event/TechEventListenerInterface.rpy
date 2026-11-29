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
# Generated Code Do Not Modify
# package org.allbinary.game.rts.technology.event

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.game.rts.technology.event:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_TechEventListenerInterface():

        from java.lang.JavaRuntimeStatic import java_inherited_overloads
        from org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface


        # Java interface
        @java_inherited_overloads
        class TechEventListenerInterface(EventListenerInterface):


            def onTechEvent(self, event: AllBinaryEventObject) -> None:
                from org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
                raise NotImplementedError()
        # from org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        return locals()

    jr_module("org.allbinary.game.rts.technology.event.TechEventListenerInterface", _jdefine_TechEventListenerInterface)

