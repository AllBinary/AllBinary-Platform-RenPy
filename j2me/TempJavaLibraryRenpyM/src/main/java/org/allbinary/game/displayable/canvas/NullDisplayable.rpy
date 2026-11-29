# Generated Code Do Not Modify
# package org.allbinary.game.displayable.canvas

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.game.displayable.canvas:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_NullDisplayable():

        from java.lang.JavaRuntimeStatic import java_inherited_overloads
        from java.lang.JavaRuntimeStatic import lazy_static
        from javax.microedition.lcdui.Canvas import Canvas


        #Temp should not be in any build
        @java_inherited_overloads
        class NullDisplayable(Canvas):
            SINGLETON: NullDisplayable = None


            @staticmethod
            def getInstance() -> NullDisplayable:
                return NullDisplayable.SINGLETON


            def __init__(self) -> None:
                super().__init__()


            def paint(self, graphics: Graphics) -> None:
                from javax.microedition.lcdui.Graphics import Graphics
                pass
        # from javax.microedition.lcdui.Graphics import Graphics


        def _NullDisplayable_SINGLETON() -> object:
            return NullDisplayable()

        lazy_static(NullDisplayable, "SINGLETON", _NullDisplayable_SINGLETON)
        return locals()

    jr_module("org.allbinary.game.displayable.canvas.NullDisplayable", _jdefine_NullDisplayable)

