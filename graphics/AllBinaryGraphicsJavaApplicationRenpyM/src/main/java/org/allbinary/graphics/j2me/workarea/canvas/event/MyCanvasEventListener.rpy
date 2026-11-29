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
# package org.allbinary.graphics.j2me.workarea.canvas.event

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.graphics.j2me.workarea.canvas.event:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_MyCanvasEventListener():



        # Java interface
        class MyCanvasEventListener:


            def delete(self, evt: MyCanvasEvent) -> None:
                raise NotImplementedError()


            # throws Exception
            def duplicate(self, evt: MyCanvasEvent) -> None:
                raise NotImplementedError()


            def select(self, evt: MyCanvasEvent) -> None:
                raise NotImplementedError()


            def rotate(self, evt: MyCanvasEvent) -> None:
                raise NotImplementedError()


            def explode(self, evt: MyCanvasEvent) -> None:
                raise NotImplementedError()


            # throws Exception
            def autoExplode(self, evt: MyCanvasEvent) -> None:
                raise NotImplementedError()


            # throws Exception
            def center(self, evt: MyCanvasEvent) -> None:
                raise NotImplementedError()
        return locals()

    jr_module("org.allbinary.graphics.j2me.workarea.canvas.event.MyCanvasEventListener", _jdefine_MyCanvasEventListener)

