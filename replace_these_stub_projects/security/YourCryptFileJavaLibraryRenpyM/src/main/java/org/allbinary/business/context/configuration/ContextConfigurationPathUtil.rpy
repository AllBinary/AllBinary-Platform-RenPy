# Generated Code Do Not Modify
# package org.allbinary.business.context.configuration

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.business.context.configuration:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_ContextConfigurationPathUtil():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


        class ContextConfigurationPathUtil:


            # throws Exception
            @staticmethod
            def getAbFile(contextName: str) -> AbFile:
                from org.allbinary.logic.io.file.AbFile import AbFile
                return None


            # throws Exception
            @staticmethod
            def getAbPath(contextName: str) -> AbPath:
                from org.allbinary.logic.io.path.AbPath import AbPath
                return None


            # throws Exception
            @staticmethod
            def getPath() -> str:
                return None


            @staticmethod
            def getFileName(contextName: str) -> str:
                return None
        # from org.allbinary.logic.io.file.AbFile import AbFile
        # from org.allbinary.logic.io.path.AbPath import AbPath
        return locals()

    jr_module("org.allbinary.business.context.configuration.ContextConfigurationPathUtil", _jdefine_ContextConfigurationPathUtil)

