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

    def _jdefine_LayerManagerLoggingBase():



        class LayerManagerLoggingBase:


            # throws Exception
            def append(self, layerInterface: AllBinaryLayer) -> None:
                pass


            def appendAt(self, layerInterface: AllBinaryLayer, index: int) -> None:
                pass


            def remove(self, layerInterface: AllBinaryLayer) -> None:
                pass


            def removeResult(self, layerManager: LayerManager, layerInterface: AllBinaryLayer, result: bool) -> None:
                pass


            def clear(self) -> None:
                pass
        return locals()

    jr_module("org.allbinary.layer.LayerManagerLoggingBase", _jdefine_LayerManagerLoggingBase)

