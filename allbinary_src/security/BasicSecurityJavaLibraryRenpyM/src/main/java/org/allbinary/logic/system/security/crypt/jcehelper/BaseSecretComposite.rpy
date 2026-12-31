# 
# AllBinary Open License Version 1 
# Copyright (c) 2025 AllBinary 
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
# package org.allbinary.logic.system.security.crypt.jcehelper

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.logic.system.security.crypt.jcehelper:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_BaseSecretComposite():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from java.lang.JavaRuntimeStatic import lazy_static


        class BaseSecretComposite:
            NULL_SECRET_COMPOSITE: BaseSecretComposite = None


            # throws Exception
            def encrypt(self, array: list[int]) -> list[int]:
                from org.allbinary.logic.NullUtil import NullUtil
                return NullUtil.getInstance().NULL_BYTE_ARRAY


            # throws Exception
            def decrypt(self, array: list[int]) -> list[int]:
                from org.allbinary.logic.NullUtil import NullUtil
                return NullUtil.getInstance().NULL_BYTE_ARRAY
        # from org.allbinary.logic.NullUtil import NullUtil


        def _BaseSecretComposite_NULL_SECRET_COMPOSITE() -> object:
            return BaseSecretComposite()

        lazy_static(BaseSecretComposite, "NULL_SECRET_COMPOSITE", _BaseSecretComposite_NULL_SECRET_COMPOSITE)
        return locals()

    jr_module("org.allbinary.logic.system.security.crypt.jcehelper.BaseSecretComposite", _jdefine_BaseSecretComposite)

