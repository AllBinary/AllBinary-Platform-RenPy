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
# package org.allbinary.image.opengles

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.image.opengles:
    from __future__ import annotations
    from allbinary_renpy import jr_module, jr_publish

    def _jdefine_OpenGLImageSpecificFactory():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
        from java.lang.JavaRuntimeStatic import lazy_static


        class OpenGLImageSpecificFactory:
            instance: OpenGLImageSpecificFactory = None

            def _init_fields(self) -> None:
                self.imageFactory: OpenGLImageFactory = OpenGLImageFactory.NULL_OPENGL_IMAGE_FACTORY
                self.updating: bool = False

            def __init__(self) -> None:
                __class__._init_fields(self)


            @staticmethod
            def getInstance() -> OpenGLImageSpecificFactory:
                return OpenGLImageSpecificFactory.instance


            def setImageFactory(self, imageFactory: OpenGLImageFactory) -> None:
                from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
                from org.allbinary.logic.string.StringMaker import StringMaker
                from org.allbinary.logic.string.StringUtil import StringUtil
                self.imageFactory = imageFactory
                PreLogUtil.put(str(StringMaker().append("Selected Image Factory: ").append(StringUtil.getInstance().toString(self.imageFactory))), self, "setImageFactory")


            def getImageFactory(self) -> OpenGLImageFactory:
                return self.imageFactory
        # from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        # from org.allbinary.logic.string.StringMaker import StringMaker
        # from org.allbinary.logic.string.StringUtil import StringUtil
        jr_publish("org.allbinary.image.opengles.OpenGLImageSpecificFactory", locals())
        from org.allbinary.image.opengles.OpenGLImageFactory import OpenGLImageFactory


        def _OpenGLImageSpecificFactory_instance() -> object:
            return OpenGLImageSpecificFactory()

        lazy_static(OpenGLImageSpecificFactory, "instance", _OpenGLImageSpecificFactory_instance)
        return locals()

    jr_module("org.allbinary.image.opengles.OpenGLImageSpecificFactory", _jdefine_OpenGLImageSpecificFactory)

