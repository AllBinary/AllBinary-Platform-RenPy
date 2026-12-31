# Generated Code Do Not Modify
# package org.allbinary.logic.visual.media

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.logic.visual.media:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_MediaIOUtil():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from java.lang.JavaRuntimeStatic import lazy_static


        class MediaIOUtil:
            instance: MediaIOUtil = None


            @staticmethod
            def getInstance() -> MediaIOUtil:
                return MediaIOUtil.instance


            def getReaderFormatNames(self) -> list[str]:
                return ImageIO.getReaderFormatNames()


            def getWriterFormatNames(self) -> list[str]:
                return ImageIO.getWriterFormatNames()
        # from javax.imageio.ImageIO import ImageIO


        def _MediaIOUtil_instance() -> object:
            return MediaIOUtil()

        lazy_static(MediaIOUtil, "instance", _MediaIOUtil_instance)
        return locals()

    jr_module("org.allbinary.logic.visual.media.MediaIOUtil", _jdefine_MediaIOUtil)

