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
# package org.allbinary.layer

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.layer:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_LayerProcessor():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from org.allbinary.layer.LayerProcessorInterface import LayerProcessorInterface


        class LayerProcessor(LayerProcessorInterface):

            def _init_fields(self) -> None:
                from org.allbinary.string.CommonStrings import CommonStrings
                self.commonStrings: CommonStrings = CommonStrings.getInstance()
                if "layerManager" not in vars(self): self.layerManager: LayerManager = None


            def __init__(self, layerManager: LayerManager) -> None:
                __class__._init_fields(self)
                self.layerManager = layerManager


            # throws Exception
            def processAt(self, allBinaryLayerManager: AllBinaryLayerManager, layerInterface: AllBinaryLayer, index: int) -> None:
                raise Exception(self.commonStrings.NOT_IMPLEMENTED)


            # throws Exception
            def isProcessorLayer(self, layerInterface: AllBinaryLayer) -> bool:
                raise Exception(self.commonStrings.NOT_IMPLEMENTED)


            def getLayerManager(self) -> LayerManager:
                return self.layerManager


            # throws Exception
            def process(self, allBinaryLayerManager: AllBinaryLayerManager) -> None:
                layerManager: LayerManager = self.getLayerManager()
                size: int = layerManager.getSize()
                for index in range(0, size):
                    self.processAt(allBinaryLayerManager, layerManager.getLayerAt(index), index)
        # from org.allbinary.string.CommonStrings import CommonStrings
        return locals()

    jr_module("org.allbinary.layer.LayerProcessor", _jdefine_LayerProcessor)

