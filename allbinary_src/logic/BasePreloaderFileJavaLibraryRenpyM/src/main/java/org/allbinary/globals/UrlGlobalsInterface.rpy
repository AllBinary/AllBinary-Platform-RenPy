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
# package org.allbinary.globals

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.globals:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_UrlGlobalsInterface():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


        class UrlGlobalsInterface:


            # throws Exception
            def getMainPath(self) -> str:
                from org.allbinary.logic.string.StringUtil import StringUtil
                return StringUtil.getInstance().EMPTY_STRING


            def getTestHtmlPath(self) -> str:
                from org.allbinary.logic.string.StringUtil import StringUtil
                return StringUtil.getInstance().EMPTY_STRING


            def getWebappPath(self) -> str:
                from org.allbinary.logic.string.StringUtil import StringUtil
                return StringUtil.getInstance().EMPTY_STRING


            def isTestingMode(self) -> bool:
                return False
        # from org.allbinary.logic.string.StringUtil import StringUtil
        return locals()

    jr_module("org.allbinary.globals.UrlGlobalsInterface", _jdefine_UrlGlobalsInterface)

