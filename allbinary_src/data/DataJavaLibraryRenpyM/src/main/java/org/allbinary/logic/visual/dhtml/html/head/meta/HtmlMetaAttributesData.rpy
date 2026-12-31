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
    from allbinary_renpy import jr_module

    def _jdefine_HtmlMetaAttributesData():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from java.lang.JavaRuntimeStatic import lazy_static


        class HtmlMetaAttributesData:
            instance: HtmlMetaAttributesData = None

            def _init_fields(self) -> None:
                self.NAME_VALUE: str = "name"
                self.HTTP_EQUIV_VALUE: str = "http-equiv"


            @staticmethod
            def getInstance() -> HtmlMetaAttributesData:
                return HtmlMetaAttributesData.instance


            def __init__(self) -> None:
                __class__._init_fields(self)


        def _HtmlMetaAttributesData_instance() -> object:
            return HtmlMetaAttributesData()

        lazy_static(HtmlMetaAttributesData, "instance", _HtmlMetaAttributesData_instance)
        return locals()

    jr_module("org.allbinary.logic.visual.dhtml.html.head.meta.HtmlMetaAttributesData", _jdefine_HtmlMetaAttributesData)

