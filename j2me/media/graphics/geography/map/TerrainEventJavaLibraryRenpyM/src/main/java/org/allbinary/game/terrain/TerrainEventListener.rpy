# Generated Code Do Not Modify
# package org.allbinary.game.terrain

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.game.terrain:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_TerrainEventListener():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from org.allbinary.game.terrain.TerrainEventListenerInterface import TerrainEventListenerInterface


        class TerrainEventListener(TerrainEventListenerInterface):

            def _init_fields(self) -> None:
                from org.allbinary.util.BasicArrayListD import BasicArrayListD
                self.list_: BasicArrayList = BasicArrayListD()

            def __init__(self) -> None:
                __class__._init_fields(self)


            def onEvent(self, eventObject: AllBinaryEventObject) -> None:
                from org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
                from org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
                from org.allbinary.logic.util.event.EventStrings import EventStrings
                ForcedLogUtil.log(EventStrings.getInstance().PERFORMANCE_MESSAGE, self)


            def onTerrainEvent(self, terrainEvent: TerrainEvent) -> None:
                self.list_.clear()
                self.list_.add(terrainEvent)


            def getList(self) -> BasicArrayList:
                from org.allbinary.util.BasicArrayList import BasicArrayList
                return self.list_
        # from org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
        # from org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        # from org.allbinary.logic.util.event.EventStrings import EventStrings
        # from org.allbinary.util.BasicArrayList import BasicArrayList
        # from org.allbinary.util.BasicArrayListD import BasicArrayListD
        return locals()

    jr_module("org.allbinary.game.terrain.TerrainEventListener", _jdefine_TerrainEventListener)

