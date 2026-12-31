# 
# AllBinary Open License Version 1 
# Copyright (c) 2003 AllBinary 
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
# package org.allbinary.game.input

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.game.input:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_SelectedRTSLayersPlayerDowngradeGameInputProcessor():

        from java.lang.JavaRuntimeStatic import java_inherited_overloads
        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from org.allbinary.game.input.SelectedRTSLayersPlayerGameInputProcessor import SelectedRTSLayersPlayerGameInputProcessor


        @java_inherited_overloads
        class SelectedRTSLayersPlayerDowngradeGameInputProcessor(SelectedRTSLayersPlayerGameInputProcessor):


            def __init__(self, selectedRTSLayersPlayerGameInput: SelectedRTSLayersPlayerGameInput) -> None:
                super().__init__(selectedRTSLayersPlayerGameInput)


            # throws Exception
            def processEvent(self, allbinaryLayerManager: AllBinaryLayerManager, gameKeyEvent: GameKeyEvent) -> None:
                from org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
                from org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
                self.selectedRTSLayersPlayerGameInput.downgrade()
        # from org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
        # from org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        return locals()

    jr_module("org.allbinary.game.input.SelectedRTSLayersPlayerDowngradeGameInputProcessor", _jdefine_SelectedRTSLayersPlayerDowngradeGameInputProcessor)

