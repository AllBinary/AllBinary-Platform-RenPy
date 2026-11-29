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
# package org.allbinary.game.ag.ai

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.game.ag.ai:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_NullAI():

        from java.lang.JavaRuntimeStatic import java_inherited_overloads
        from org.allbinary.ai.ArtificialIntelligence import ArtificialIntelligence


        @java_inherited_overloads
        class NullAI(ArtificialIntelligence):


            def __init__(self) -> None:
                super().__init__()


            # throws Exception
            def processAI(self, allBinaryLayerManager: AllBinaryLayerManager) -> None:
                from org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
                pass
        # from org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        return locals()

    jr_module("org.allbinary.game.ag.ai.NullAI", _jdefine_NullAI)

