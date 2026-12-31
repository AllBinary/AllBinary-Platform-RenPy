# Generated Code Do Not Modify
# package org.allbinary.logic.util.cache

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.logic.util.cache:
    from __future__ import annotations
    from allbinary_renpy import jr_module, jr_publish

    def _jdefine_CacheTypeFactory():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from java.lang.JavaRuntimeStatic import lazy_static


        class CacheTypeFactory:
            instance: CacheTypeFactory = None

            def _init_fields(self) -> None:
                from org.allbinary.logic.string.StringUtil import StringUtil
                self.NO_CACHE: CacheType = CacheType(StringUtil.getInstance().EMPTY_STRING, StringUtil.getInstance().EMPTY_STRING)
                self.CACHE: CacheType = CacheType(StringUtil.getInstance().EMPTY_STRING, StringUtil.getInstance().EMPTY_STRING)
                self.SET: CacheType = CacheType(StringUtil.getInstance().EMPTY_STRING, "Set")
                self.CACHE_VECTOR: CacheType = CacheType(StringUtil.getInstance().EMPTY_STRING, StringUtil.getInstance().EMPTY_STRING)

            def __init__(self) -> None:
                __class__._init_fields(self)


            @staticmethod
            def getInstance() -> CacheTypeFactory:
                return CacheTypeFactory.instance
        # from org.allbinary.logic.string.StringUtil import StringUtil
        jr_publish("org.allbinary.logic.util.cache.CacheTypeFactory", locals())
        from org.allbinary.logic.util.cache.CacheType import CacheType


        def _CacheTypeFactory_instance() -> object:
            return CacheTypeFactory()

        lazy_static(CacheTypeFactory, "instance", _CacheTypeFactory_instance)
        return locals()

    jr_module("org.allbinary.logic.util.cache.CacheTypeFactory", _jdefine_CacheTypeFactory)

