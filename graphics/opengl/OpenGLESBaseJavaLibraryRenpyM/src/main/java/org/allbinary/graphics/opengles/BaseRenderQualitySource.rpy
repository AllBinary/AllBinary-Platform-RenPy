# Generated Code Do Not Modify
# package org.allbinary.graphics.opengles

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.graphics.opengles:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_BaseRenderQualitySource():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from org.allbinary.graphics.opengles.RenderQualitySource import RenderQualitySource


        # No demo is active unless the game supplies one. 
        class BaseRenderQualitySource(RenderQualitySource):


            def scene(self) -> int:
                from org.allbinary.graphics.opengles.FrameQuality import FrameQuality
                return FrameQuality.NONE


            def targetMs(self) -> int:
                return 33
        return locals()

    jr_module("org.allbinary.graphics.opengles.BaseRenderQualitySource", _jdefine_BaseRenderQualitySource)

