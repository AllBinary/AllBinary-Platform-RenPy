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
# package org.allbinary.game.tracking

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.game.tracking:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_TrackingEventFactory():

        from org.allbinary.logic.util.event.AllBinaryEventObjectFactoryInterface import AllBinaryEventObjectFactoryInterface


        class TrackingEventFactory(AllBinaryEventObjectFactoryInterface):


            def __init__(self) -> None:
                pass


            def getInstance(self) -> AllBinaryEventObject:
                from org.allbinary.game.tracking.TrackingEvent import TrackingEvent
                from org.allbinary.game.tracking.TrackingEventHandler import TrackingEventHandler
                from org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
                return TrackingEvent(TrackingEventHandler.getInstance())
        # from org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        return locals()

    jr_module("org.allbinary.game.tracking.TrackingEventFactory", _jdefine_TrackingEventFactory)

