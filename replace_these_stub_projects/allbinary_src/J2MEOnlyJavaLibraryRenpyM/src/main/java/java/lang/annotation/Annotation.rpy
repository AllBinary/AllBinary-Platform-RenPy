# Generated Code Do Not Modify
# package java.lang.annotation

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in java.lang.annotation:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_Annotation():



        # Java interface
        class Annotation:


            def annotationType(self) -> type:
                raise NotImplementedError()
        return locals()

    jr_module("java.lang.annotation.Annotation", _jdefine_Annotation)

