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

    def _jdefine_TrackingEvent():

        from java.lang.JavaRuntimeStatic import java_inherited_overloads
        from org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject


        @java_inherited_overloads
        class TrackingEvent(AllBinaryEventObject):
            def _java_defaults(self):
                vars(self).setdefault("layerInterface", None)

            def _init_fields(self) -> None:
                from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
                self.layerInterface: AllBinaryLayer = AllBinaryLayer.NULL_ALLBINARY_LAYER


            def __init__(self, allBinaryLayerInterface: object) -> None:
                __class__._java_defaults(self)
                from org.allbinary.game.tracking.TrackingEventHandler import TrackingEventHandler
                from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
                super().__init__(allBinaryLayerInterface)
                __class__._init_fields(self)
                if allBinaryLayerInterface != TrackingEventHandler.getInstance():
                    self.setLayerInterface(allBinaryLayerInterface)


            def init(self, anyType: object) -> None:
                self.setSource(anyType)


            def getLayerInterface(self) -> AllBinaryLayer:
                from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
                return self.layerInterface


            def setLayerInterface(self, layerInterface: AllBinaryLayer) -> None:
                from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
                self.layerInterface = layerInterface


            def setLayerInterfaceForCircularStaticPool(self, layerInterface: AllBinaryLayer) -> None:
                from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
                self.layerInterface = layerInterface


            def toString(self) -> str:
                from org.allbinary.logic.string.StringMaker import StringMaker
                stringBuffer: StringMaker = StringMaker()
                stringBuffer.append("TrackingEvent: \n")
                stringBuffer.append("LayerInterface: ")
                stringBuffer.append(str(self.layerInterface))
                return str(stringBuffer)

            def __str__(self) -> str:
                return self.toString()
        # from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        # from org.allbinary.logic.string.StringMaker import StringMaker
        return locals()

    jr_module("org.allbinary.game.tracking.TrackingEvent", _jdefine_TrackingEvent)

