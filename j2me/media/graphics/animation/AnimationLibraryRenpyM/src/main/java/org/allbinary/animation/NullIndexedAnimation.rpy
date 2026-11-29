# Generated Code Do Not Modify
# package org.allbinary.animation

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.animation:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_NullIndexedAnimation():

        from java.lang.JavaRuntimeStatic import java_inherited_overloads
        from org.allbinary.animation.IndexedAnimation import IndexedAnimation


        @java_inherited_overloads
        class NullIndexedAnimation(IndexedAnimation):


            def __init__(self, animationBehavior: AnimationBehavior) -> None:
                super().__init__(animationBehavior)


            # throws Exception
            def getAnimationSize(self) -> int:
                return 0
        return locals()

    jr_module("org.allbinary.animation.NullIndexedAnimation", _jdefine_NullIndexedAnimation)

