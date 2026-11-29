# Generated Code Do Not Modify
# package org.allbinary.graphics.form.item

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.graphics.form.item:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_ABCustomItemInterface():



        # Java interface
        class ABCustomItemInterface:


            def getMinimumWidth(self) -> int:
                raise NotImplementedError()


            def getMinimumHeight(self) -> int:
                raise NotImplementedError()


            def getLabel(self) -> str:
                raise NotImplementedError()


            def paintXY(self, graphics: Graphics, x: int, y: int) -> None:
                from javax.microedition.lcdui.Graphics import Graphics
                raise NotImplementedError()


            def paintUnselected(self, graphics: Graphics, x: int, y: int) -> None:
                from javax.microedition.lcdui.Graphics import Graphics
                raise NotImplementedError()
        # from javax.microedition.lcdui.Graphics import Graphics
        return locals()

    jr_module("org.allbinary.graphics.form.item.ABCustomItemInterface", _jdefine_ABCustomItemInterface)

