# Generated Code Do Not Modify
# package org.allbinary.logic.util.cache

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.logic.util.cache:
    from __future__ import annotations
    from allbinary_renpy import jr_module, jr_publish

    def _jdefine_PoolTypeFactory():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from java.lang.JavaRuntimeStatic import lazy_static


        class PoolTypeFactory:
            instance: PoolTypeFactory = None

            def _init_fields(self) -> None:
                self.VECTOR_POOL: PoolType = PoolType(CacheTypeFactory.getInstance().NO_CACHE)

            def __init__(self) -> None:
                __class__._init_fields(self)


            @staticmethod
            def getInstance() -> PoolTypeFactory:
                return PoolTypeFactory.instance
        jr_publish("org.allbinary.logic.util.cache.PoolTypeFactory", locals())
        from org.allbinary.logic.util.cache.PoolType import PoolType
        jr_publish("org.allbinary.logic.util.cache.PoolTypeFactory", locals())
        from org.allbinary.logic.util.cache.CacheTypeFactory import CacheTypeFactory


        def _PoolTypeFactory_instance() -> object:
            return PoolTypeFactory()

        lazy_static(PoolTypeFactory, "instance", _PoolTypeFactory_instance)
        return locals()

    jr_module("org.allbinary.logic.util.cache.PoolTypeFactory", _jdefine_PoolTypeFactory)

