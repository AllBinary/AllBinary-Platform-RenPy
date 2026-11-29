# Generated Code Do Not Modify
# package org.allbinary.game.input

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.game.input:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_AndroidAPI1KeyFactory():

        from java.lang.JavaRuntimeStatic import java_inherited_overloads
        from java.lang.JavaRuntimeStatic import lazy_static
        from org.allbinary.game.input.AndroidKeyFactory import AndroidKeyFactory


        @java_inherited_overloads
        class AndroidAPI1KeyFactory(AndroidKeyFactory):
            instance: object = None


            @staticmethod
            def getInstance() -> AndroidAPI1KeyFactory:
                from org.allbinary.logic.NullUtil import NullUtil
                if AndroidAPI1KeyFactory.instance == NullUtil.getInstance().NULL_OBJECT:
                    AndroidAPI1KeyFactory.instance = AndroidAPI1KeyFactory()
                return AndroidAPI1KeyFactory.instance


            def __init__(self) -> None:
                super().__init__()
        # from org.allbinary.logic.NullUtil import NullUtil


        def _AndroidAPI1KeyFactory_instance() -> object:
            from org.allbinary.logic.NullUtil import NullUtil
            return NullUtil.getInstance().NULL_OBJECT

        lazy_static(AndroidAPI1KeyFactory, "instance", _AndroidAPI1KeyFactory_instance)
        return locals()

    jr_module("org.allbinary.game.input.AndroidAPI1KeyFactory", _jdefine_AndroidAPI1KeyFactory)

