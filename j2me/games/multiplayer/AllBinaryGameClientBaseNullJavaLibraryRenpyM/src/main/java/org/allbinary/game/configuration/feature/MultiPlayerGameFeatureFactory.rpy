# Generated Code Do Not Modify
# package org.allbinary.game.configuration.feature

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.game.configuration.feature:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_MultiPlayerGameFeatureFactory():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from java.lang.JavaRuntimeStatic import lazy_static


        class MultiPlayerGameFeatureFactory:
            instance: MultiPlayerGameFeatureFactory = None


            @staticmethod
            def getInstance() -> MultiPlayerGameFeatureFactory:
                return MultiPlayerGameFeatureFactory.instance


            def __init__(self) -> None:
                pass


            def addCommands(self, anyType: object) -> None:
                from javax.microedition.lcdui.Canvas import Canvas
                from org.allbinary.game.commands.GameCommandsFactory import GameCommandsFactory
                gameCommandsFactory: GameCommandsFactory = GameCommandsFactory.getInstance()
                canvas: Canvas = anyType
                canvas.addCommand(gameCommandsFactory.QUIT_COMMAND)
        # from javax.microedition.lcdui.Canvas import Canvas
        # from org.allbinary.game.commands.GameCommandsFactory import GameCommandsFactory


        def _MultiPlayerGameFeatureFactory_instance() -> object:
            return MultiPlayerGameFeatureFactory()

        lazy_static(MultiPlayerGameFeatureFactory, "instance", _MultiPlayerGameFeatureFactory_instance)
        return locals()

    jr_module("org.allbinary.game.configuration.feature.MultiPlayerGameFeatureFactory", _jdefine_MultiPlayerGameFeatureFactory)

