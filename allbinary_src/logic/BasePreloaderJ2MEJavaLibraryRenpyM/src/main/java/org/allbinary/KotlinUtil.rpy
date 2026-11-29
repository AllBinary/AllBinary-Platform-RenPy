# Generated Code Do Not Modify
# package org.allbinary

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_KotlinUtil():



        class KotlinUtil:


            @staticmethod
            def isKotlin() -> bool:
                return False


            @staticmethod
            def getShortName() -> str:
                from org.allbinary.logic.string.StringUtil import StringUtil
                return StringUtil.getInstance().EMPTY_STRING
        # from org.allbinary.logic.string.StringUtil import StringUtil
        return locals()

    jr_module("org.allbinary.KotlinUtil", _jdefine_KotlinUtil)

