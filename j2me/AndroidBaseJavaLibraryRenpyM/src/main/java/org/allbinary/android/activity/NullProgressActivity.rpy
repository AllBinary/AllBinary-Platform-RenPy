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
# package org.allbinary.android.activity

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.android.activity:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_NullProgressActivity():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from java.lang.JavaRuntimeStatic import lazy_static
        from org.allbinary.android.activity.ProgressActivityInterface import ProgressActivityInterface


        class NullProgressActivity(ProgressActivityInterface):
            NULL_PROGRESS_ACTIVITY: NullProgressActivity = None


            def runOnUiThread(self, action: object) -> None:
                pass


            def onDismissTitleProgressBar(self) -> None:
                pass


            def onShowTitleProgressBar(self, value: int, indeterminate: bool) -> None:
                pass


            def onTitleProgressBarSetProgress(self, value: int) -> None:
                pass


        def _NullProgressActivity_NULL_PROGRESS_ACTIVITY() -> object:
            return NullProgressActivity()

        lazy_static(NullProgressActivity, "NULL_PROGRESS_ACTIVITY", _NullProgressActivity_NULL_PROGRESS_ACTIVITY)
        return locals()

    jr_module("org.allbinary.android.activity.NullProgressActivity", _jdefine_NullProgressActivity)

