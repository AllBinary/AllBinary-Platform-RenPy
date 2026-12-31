# Generated Code Do Not Modify
# package org.allbinary

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_AndroidResources():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from java.lang.JavaRuntimeStatic import lazy_static


        class AndroidResources:
            instance: AndroidResources = None

            def _init_fields(self) -> None:
                from org.allbinary.game.testgamedemo.R import R
                self.drawable: drawable = R.drawable()
                self.id: id = R.id()
                self.layout: layout = R.layout()
                self.raw: raw = R.raw()
                self.string: string = R.string()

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

