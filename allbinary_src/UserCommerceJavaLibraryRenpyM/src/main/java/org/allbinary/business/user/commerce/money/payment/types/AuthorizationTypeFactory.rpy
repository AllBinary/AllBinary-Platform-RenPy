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
# package org.allbinary.business.user.commerce.money.payment.types

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.business.user.commerce.money.payment.types:
    from __future__ import annotations
    from allbinary_renpy import jr_module, jr_publish

    def _jdefine_AuthorizationTypeFactory():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from java.lang.JavaRuntimeStatic import lazy_static


        class AuthorizationTypeFactory:
            instance: AuthorizationTypeFactory = None

            def _init_fields(self) -> None:
                self.NONE: AuthorizationType = AuthorizationType("None")
                self.VOICE: AuthorizationType = AuthorizationType("Voice")
                self.RETINAL: AuthorizationType = AuthorizationType("Retinal")
                self.IMAGE: AuthorizationType = AuthorizationType("Image")
                self.DNA: AuthorizationType = AuthorizationType("DNA")
                self.PRINT: AuthorizationType = AuthorizationType("Print")
                self.CHIP: AuthorizationType = AuthorizationType("Chip")

            def __init__(self) -> None:
                __class__._init_fields(self)


            @staticmethod
            def getInstance() -> AuthorizationTypeFactory:
                return AuthorizationTypeFactory.instance
        jr_publish("org.allbinary.business.user.commerce.money.payment.types.AuthorizationTypeFactory", locals())
        from org.allbinary.business.user.commerce.money.payment.types.AuthorizationType import AuthorizationType


        def _AuthorizationTypeFactory_instance() -> object:
            return AuthorizationTypeFactory()

        lazy_static(AuthorizationTypeFactory, "instance", _AuthorizationTypeFactory_instance)
        return locals()

    jr_module("org.allbinary.business.user.commerce.money.payment.types.AuthorizationTypeFactory", _jdefine_AuthorizationTypeFactory)

