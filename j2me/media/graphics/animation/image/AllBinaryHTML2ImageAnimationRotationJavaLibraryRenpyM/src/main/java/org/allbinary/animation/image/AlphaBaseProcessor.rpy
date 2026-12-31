# 
# AllBinary Open License Version 1 
# Copyright (c) 2022 AllBinary 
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
# package org.allbinary.animation.image

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.animation.image:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_AlphaBaseProcessor():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from java.lang.JavaRuntimeStatic import lazy_static


        class AlphaBaseProcessor:
            instance: AlphaBaseProcessor = None


            @staticmethod
            def getInstance() -> AlphaBaseProcessor:
                return AlphaBaseProcessor.instance


            def setAlpha(self, imageModifierUtil: ImageModifierUtil, originalImage: Image, imageToShow: Image, alpha: int) -> None:
                from javax.microedition.lcdui.Image import Image
                from org.allbinary.media.image.ImageModifierUtil import ImageModifierUtil
                pass
        # from javax.microedition.lcdui.Image import Image
        # from org.allbinary.media.image.ImageModifierUtil import ImageModifierUtil


        def _AlphaBaseProcessor_instance() -> object:
            return AlphaBaseProcessor()

        lazy_static(AlphaBaseProcessor, "instance", _AlphaBaseProcessor_instance)
        return locals()

    jr_module("org.allbinary.animation.image.AlphaBaseProcessor", _jdefine_AlphaBaseProcessor)

