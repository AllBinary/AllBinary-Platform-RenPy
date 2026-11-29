# Generated Code Do Not Modify
# package org.allbinary

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_AndroidResources():

        from java.lang.JavaRuntimeStatic import lazy_static


        class AndroidResources:
            instance: AndroidResources = None

            def _init_fields(self) -> None:
                from org.allbinary.game.testgamedemo.R import R
                self.drawable: drawable = drawable()
                self.id: id = id()
                self.layout: layout = layout()
                self.raw: raw = raw()
                self.string: string = string()

            def __init__(self) -> None:
                __class__._init_fields(self)


            @staticmethod
            def getInstance() -> AndroidResources:
                return AndroidResources.instance
        # from org.allbinary.game.testgamedemo.R import R


        def _AndroidResources_instance() -> object:
            return AndroidResources()

        lazy_static(AndroidResources, "instance", _AndroidResources_instance)
        return locals()

    jr_module("org.allbinary.AndroidResources", _jdefine_AndroidResources)

