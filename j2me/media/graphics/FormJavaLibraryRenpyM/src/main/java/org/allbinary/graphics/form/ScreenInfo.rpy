# Generated Code Do Not Modify
# package org.allbinary.graphics.form

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.graphics.form:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_ScreenInfo():

        from java.lang.JavaRuntimeStatic import lazy_static


        class ScreenInfo:
            instance: ScreenInfo = None

            def _init_fields(self) -> None:
                self.SMALL_WIDTH: int = 320
                self.SMALL_HEIGHT: int = 240
                self.MEDIUM_WIDTH: int = 800
                self.MEDIUM_HEIGHT: int = 600

            def __init__(self) -> None:
                __class__._init_fields(self)


            @staticmethod
            def getInstance() -> ScreenInfo:
                return ScreenInfo.instance


        def _ScreenInfo_instance() -> object:
            return ScreenInfo()

        lazy_static(ScreenInfo, "instance", _ScreenInfo_instance)
        return locals()

    jr_module("org.allbinary.graphics.form.ScreenInfo", _jdefine_ScreenInfo)

