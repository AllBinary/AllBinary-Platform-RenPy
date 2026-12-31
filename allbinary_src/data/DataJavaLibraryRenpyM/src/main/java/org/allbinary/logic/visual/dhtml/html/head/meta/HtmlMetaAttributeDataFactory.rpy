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
# package org.allbinary.logic.visual.dhtml.html.head.meta

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.logic.visual.dhtml.html.head.meta:
    from __future__ import annotations
    from allbinary_renpy import jr_module, jr_publish

    def _jdefine_HtmlMetaAttributeDataFactory():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from java.lang.JavaRuntimeStatic import lazy_static


        class HtmlMetaAttributeDataFactory:
            instance: HtmlMetaAttributeDataFactory = None

            def _init_fields(self) -> None:
                self.NAME: HtmlMetaAttributeData = HtmlMetaAttributeData(0, "HTMLMETA_ATTRIBUTE_NAME")
                self.HTTP_EQUIV: HtmlMetaAttributeData = HtmlMetaAttributeData(1, "HTMLMETA_ATTRIBUTE_HTTPEQUIV")
                self.CONTENT: HtmlMetaAttributeData = HtmlMetaAttributeData(2, "HTMLMETA_ATTRIBUTE_CONTENT")


            @staticmethod
            def getInstance() -> HtmlMetaAttributeDataFactory:
                return HtmlMetaAttributeDataFactory.instance


            def __init__(self) -> None:
                __class__._init_fields(self)
        jr_publish("org.allbinary.logic.visual.dhtml.html.head.meta.HtmlMetaAttributeDataFactory", locals())
        from org.allbinary.logic.visual.dhtml.html.head.meta.HtmlMetaAttributeData import HtmlMetaAttributeData


        def _HtmlMetaAttributeDataFactory_instance() -> object:
            return HtmlMetaAttributeDataFactory()

        lazy_static(HtmlMetaAttributeDataFactory, "instance", _HtmlMetaAttributeDataFactory_instance)
        return locals()

    jr_module("org.allbinary.logic.visual.dhtml.html.head.meta.HtmlMetaAttributeDataFactory", _jdefine_HtmlMetaAttributeDataFactory)

