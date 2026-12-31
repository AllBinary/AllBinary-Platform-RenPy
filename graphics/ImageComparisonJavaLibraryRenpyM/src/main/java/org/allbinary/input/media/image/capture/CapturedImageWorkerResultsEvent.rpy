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
# package org.allbinary.input.media.image.capture

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.input.media.image.capture:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_CapturedImageWorkerResultsEvent():

        from java.lang.JavaRuntimeStatic import java_inherited_overloads
        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject


        @java_inherited_overloads
        class CapturedImageWorkerResultsEvent(AllBinaryEventObject):
            def _java_defaults(self):
                vars(self).setdefault("frame", None)
                vars(self).setdefault("bufferedImage", None)

            def _init_fields(self) -> None:
                if "frame" not in vars(self): self.frame: int = None
                if "bufferedImage" not in vars(self): self.bufferedImage: BufferedImage = None


            def __init__(self, anyType: object, frame: int, bufferedImage: BufferedImage) -> None:
                __class__._java_defaults(self)
                super().__init__(anyType)
                __class__._init_fields(self)
                self.frame = frame
                self.setBufferedImage(bufferedImage)


            def getBufferedImage(self) -> BufferedImage:
                return self.bufferedImage


            def setBufferedImage(self, bufferedImage: BufferedImage) -> None:
                self.bufferedImage = bufferedImage


            def getFrame(self) -> int:
                return self.frame
        # from java.awt.image.BufferedImage import BufferedImage
        return locals()

    jr_module("org.allbinary.input.media.image.capture.CapturedImageWorkerResultsEvent", _jdefine_CapturedImageWorkerResultsEvent)

