# Generated Code Do Not Modify
# package org.bouncycastle.jce.provider

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.bouncycastle.jce.provider:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_BouncyCastleProvider():

        from java.lang.JavaRuntimeStatic import java_inherited_overloads
        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from java.security.Provider import Provider


        @java_inherited_overloads
        class BouncyCastleProvider(Provider):
            info: str = "BouncyCastle Security Provider v1.41"
            PROVIDER_NAME: str = "BC"


            def __init__(self) -> None:
                super().__init__(BouncyCastleProvider.PROVIDER_NAME, 1.41, BouncyCastleProvider.info)


            def setParameter(self, parameterName: str, parameter: object) -> None:
                pass
        return locals()

    jr_module("org.bouncycastle.jce.provider.BouncyCastleProvider", _jdefine_BouncyCastleProvider)

