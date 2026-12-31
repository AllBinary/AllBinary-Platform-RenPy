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
# package org.allbinary.game.ag.ai.sequence

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.game.ag.ai.sequence:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_ComboSequenceAI():

        from java.lang.JavaRuntimeStatic import java_super_call
        from java.lang.JavaRuntimeStatic import java_inherited_overloads
        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from org.allbinary.game.ag.ai.sequence.SequenceAI import SequenceAI


        @java_inherited_overloads
        class ComboSequenceAI(SequenceAI):


            def __init__(self, artificialIntelligenceInterface: list[ArtificialIntelligenceInterface], ownerLayerInterface: AllBinaryLayer, gameInput: GameInput) -> None:
                from org.allbinary.ai.ArtificialIntelligenceInterface import ArtificialIntelligenceInterface
                from org.allbinary.game.input.GameInput import GameInput
                from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
                super().__init__(artificialIntelligenceInterface, ownerLayerInterface, gameInput)


            # throws Exception
            def processAI(self, allBinaryLayerManager: AllBinaryLayerManager) -> None:
                from org.allbinary.ai.ArtificialIntelligenceInterface import ArtificialIntelligenceInterface
                from org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
                artificialIntelligenceInterfaceArray: list[ArtificialIntelligenceInterface] = self.getArtificialIntelligenceInterface()
                size: int = len(artificialIntelligenceInterfaceArray)
                for index in range(0, size):
                    self.setIndex(index)
                    java_super_call(super(), "processAI", allBinaryLayerManager)
        # from org.allbinary.ai.ArtificialIntelligenceInterface import ArtificialIntelligenceInterface
        # from org.allbinary.game.input.GameInput import GameInput
        # from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        # from org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        return locals()

    jr_module("org.allbinary.game.ag.ai.sequence.ComboSequenceAI", _jdefine_ComboSequenceAI)

