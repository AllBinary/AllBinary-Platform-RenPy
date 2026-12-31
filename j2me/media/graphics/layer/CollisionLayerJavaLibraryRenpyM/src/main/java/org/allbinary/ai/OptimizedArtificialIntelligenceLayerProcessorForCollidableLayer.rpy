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
# package org.allbinary.ai

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.ai:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_OptimizedArtificialIntelligenceLayerProcessorForCollidableLayer():

        from java.lang.JavaRuntimeStatic import java_inherited_overloads
        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from org.allbinary.layer.LayerProcessor import LayerProcessor


        @java_inherited_overloads
        class OptimizedArtificialIntelligenceLayerProcessorForCollidableLayer(LayerProcessor):


            def __init__(self) -> None:
                from org.allbinary.ai.OptimizedArtificialIntelligenceLayerManager import OptimizedArtificialIntelligenceLayerManager
                super().__init__(OptimizedArtificialIntelligenceLayerManager())


            # throws Exception
            def processAt(self, allBinaryLayerManager: AllBinaryLayerManager, layerInterface: AllBinaryLayer, index: int) -> None:
                from org.allbinary.game.layer.CollidableCompositeLayer import CollidableCompositeLayer
                from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
                from org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
                artificialIntelligenceCompositeInterface: CollidableCompositeLayer = layerInterface
                artificialIntelligenceCompositeInterface.getArtificialIntelligenceInterface().processAI(allBinaryLayerManager)


            # throws Exception
            def isProcessorLayer(self, layerInterface: AllBinaryLayer) -> bool:
                from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
                if layerInterface.implmentsArtificialIntelligenceCompositeInterface():
                    return True
                else:
                    return False
        # from org.allbinary.game.layer.CollidableCompositeLayer import CollidableCompositeLayer
        # from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        # from org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        return locals()

    jr_module("org.allbinary.ai.OptimizedArtificialIntelligenceLayerProcessorForCollidableLayer", _jdefine_OptimizedArtificialIntelligenceLayerProcessorForCollidableLayer)

