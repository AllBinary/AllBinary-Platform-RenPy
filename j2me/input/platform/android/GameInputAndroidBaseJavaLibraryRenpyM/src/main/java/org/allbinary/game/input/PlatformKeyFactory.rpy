# Generated Code Do Not Modify
# package org.allbinary.game.input

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.game.input:
    from __future__ import annotations
    from allbinary_renpy import jr_module, jr_publish

    def _jdefine_PlatformKeyFactory():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from java.lang.JavaRuntimeStatic import lazy_static


        class PlatformKeyFactory:
            instance: object = None

            def _init_fields(self) -> None:
                self.androidKeyFactory: AndroidKeyFactory = ActivityFractureControllerUtilFactory.getInstance()

            def __init__(self) -> None:
                __class__._init_fields(self)


            @staticmethod
            def getInstance() -> PlatformKeyFactory:
                from org.allbinary.logic.NullUtil import NullUtil
                if PlatformKeyFactory.instance is NullUtil.getInstance().NULL_OBJECT:
                    PlatformKeyFactory.instance = PlatformKeyFactory()
                return PlatformKeyFactory.instance


            def getString(self, keyCode: int) -> str:
                from org.allbinary.game.input.AndroidGameKey import AndroidGameKey
                return AndroidGameKey.getString(keyCode)


            def isSubmission(self, input: Input) -> bool:
                return self.androidKeyFactory.isSubmission(input)


            def isDelete(self, input: Input) -> bool:
                return self.androidKeyFactory.isDelete(input)


            def isBackSpace(self, input: Input) -> bool:
                return self.androidKeyFactory.isBackSpace(input)


            def isLeft(self, input: Input) -> bool:
                return self.androidKeyFactory.isLeft(input)


            def isRight(self, input: Input) -> bool:
                return self.androidKeyFactory.isRight(input)


            def isUp(self, input: Input) -> bool:
                return self.androidKeyFactory.isUp(input)


            def isDown(self, input: Input) -> bool:
                return self.androidKeyFactory.isDown(input)


            def isEnter(self, input: Input) -> bool:
                return self.androidKeyFactory.isEnter(input)
        # from org.allbinary.logic.NullUtil import NullUtil
        jr_publish("org.allbinary.game.input.PlatformKeyFactory", locals())
        from org.allbinary.game.input.ActivityFractureControllerUtilFactory import ActivityFractureControllerUtilFactory


        def _PlatformKeyFactory_instance() -> object:
            from org.allbinary.logic.NullUtil import NullUtil
            return NullUtil.getInstance().NULL_OBJECT

        lazy_static(PlatformKeyFactory, "instance", _PlatformKeyFactory_instance)
        return locals()

    jr_module("org.allbinary.game.input.PlatformKeyFactory", _jdefine_PlatformKeyFactory)

