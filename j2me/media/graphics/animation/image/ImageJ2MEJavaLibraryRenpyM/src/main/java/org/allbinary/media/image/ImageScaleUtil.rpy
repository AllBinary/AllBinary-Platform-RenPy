#
# AllBinary Open License Version 1
# Copyright (c) 2011 AllBinary
# 
# By agreeing to this license you and any business entity you represent are
# legally bound to the AllBinary Open License Version 1 legal agreement.
# 
# You may obtain the AllBinary Open License Version 1 legal agreement from
# AllBinary or the root directory of AllBinary's AllBinary Platform repository.
# 
# Created By: Travis Berthelot
#  
# Generated Code Do Not Modify
# package org.allbinary.media.image

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.media.image:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_ImageScaleUtil():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from java.lang.JavaRuntimeStatic import lazy_static


        class ImageScaleUtil:
            instance: ImageScaleUtil = None


            @staticmethod
            def getInstance() -> ImageScaleUtil:
                return ImageScaleUtil.instance


            def __init__(self) -> None:
                pass


            # throws Exception
            def createImage2(self, imageCache: ImageCache, originalImage: Image, scaleNominatorX: float, scaleDenominatorX: float, scaleNominatorY: float, scaleDenominatorY: float, cached: bool) -> Image:
                from javax.microedition.lcdui.Image import Image
                from org.allbinary.image.ImageCache import ImageCache
                return self.createImage3(imageCache, originalImage, scaleNominatorX, scaleDenominatorX, scaleNominatorY, scaleDenominatorY, cached, True)


            # throws Exception
            def createImage3(self, imageCache: ImageCache, originalImage: Image, scaleNominatorX: float, scaleDenominatorX: float, scaleNominatorY: float, scaleDenominatorY: float, cached: bool, mutable: bool) -> Image:
                from javax.microedition.lcdui.Image import Image
                from org.allbinary.image.ImageCache import ImageCache
                return originalImage
        # from javax.microedition.lcdui.Image import Image
        # from org.allbinary.image.ImageCache import ImageCache


        def _ImageScaleUtil_instance() -> object:
            return ImageScaleUtil()

        lazy_static(ImageScaleUtil, "instance", _ImageScaleUtil_instance)
        return locals()

    jr_module("org.allbinary.media.image.ImageScaleUtil", _jdefine_ImageScaleUtil)

