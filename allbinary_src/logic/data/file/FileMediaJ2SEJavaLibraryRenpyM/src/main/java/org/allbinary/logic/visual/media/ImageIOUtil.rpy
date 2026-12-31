# Generated Code Do Not Modify
# package org.allbinary.logic.visual.media

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.logic.visual.media:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_ImageIOUtil():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


        class ImageIOUtil:


            # throws Exception
            @staticmethod
            def read(file: AbFile) -> BufferedImage:
                from org.allbinary.logic.io.file.AbFile import AbFile
                from org.allbinary.logic.io.file.AbFileNativeUtil import AbFileNativeUtil
                return ImageIO.read(AbFileNativeUtil.get(file))


            # throws Exception
            @staticmethod
            def write(renderedImage: RenderedImage, name: str, file: AbFile) -> bool:
                from org.allbinary.logic.io.file.AbFile import AbFile
                from org.allbinary.logic.io.file.AbFileNativeUtil import AbFileNativeUtil
                return ImageIO.write(renderedImage, name, AbFileNativeUtil.get(file))
        # from java.awt.image.BufferedImage import BufferedImage
        # from java.awt.image.RenderedImage import RenderedImage
        # from javax.imageio.ImageIO import ImageIO
        # from org.allbinary.logic.io.file.AbFile import AbFile
        # from org.allbinary.logic.io.file.AbFileNativeUtil import AbFileNativeUtil
        return locals()

    jr_module("org.allbinary.logic.visual.media.ImageIOUtil", _jdefine_ImageIOUtil)

