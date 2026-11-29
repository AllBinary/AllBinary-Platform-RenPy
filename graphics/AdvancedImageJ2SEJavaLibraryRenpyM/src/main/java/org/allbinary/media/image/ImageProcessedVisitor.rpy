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
# package org.allbinary.media.image

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.media.image:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_ImageProcessedVisitor():

        from java.lang.JavaRuntimeStatic import java_inherited_overloads
        from org.allbinary.media.image.ImageProcessorInputCompositeInterface import ImageProcessorInputCompositeInterface


        # Java interface
        @java_inherited_overloads
        class ImageProcessedVisitor(ImageProcessorInputCompositeInterface):


            # throws IOException
            def visit(self, generatedBufferedImage: BufferedImage, nameEnding: str, index: int) -> None:
                raise NotImplementedError()
        # from java.awt.image.BufferedImage import BufferedImage
        # from java.io.IOException import IOException
        return locals()

    jr_module("org.allbinary.media.image.ImageProcessedVisitor", _jdefine_ImageProcessedVisitor)

