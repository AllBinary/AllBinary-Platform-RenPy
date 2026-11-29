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

    def _jdefine_NumberLayersSequenceAIFactory():



        class NumberLayersSequenceAIFactory:


            def getInstance(self, numberOfEnemiesLeft: int, artificialIntelligenceInterface: list[ArtificialIntelligenceInterface], ownerLayerInterface: AllBinaryLayer, gameInput: GameInput) -> ArtificialIntelligenceInterface:
                from org.allbinary.game.ag.ai.sequence.NumberLayersSequenceAI import NumberLayersSequenceAI
                from org.allbinary.ai.ArtificialIntelligenceInterface import ArtificialIntelligenceInterface
                from org.allbinary.game.input.GameInput import GameInput
                from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
                return NumberLayersSequenceAI(numberOfEnemiesLeft, artificialIntelligenceInterface, ownerLayerInterface, gameInput)
        # from org.allbinary.ai.ArtificialIntelligenceInterface import ArtificialIntelligenceInterface
        # from org.allbinary.game.input.GameInput import GameInput
        # from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        return locals()

    jr_module("org.allbinary.game.ag.ai.sequence.NumberLayersSequenceAIFactory", _jdefine_NumberLayersSequenceAIFactory)

