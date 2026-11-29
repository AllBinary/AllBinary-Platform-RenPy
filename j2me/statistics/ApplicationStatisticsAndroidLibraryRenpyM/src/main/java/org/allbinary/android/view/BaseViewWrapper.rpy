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
# package org.allbinary.android.view

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.android.view:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_BaseViewWrapper():

        from java.lang.JavaRuntimeStatic import lazy_static


        class BaseViewWrapper:
            NULL_VIEW_WRAPPER: BaseViewWrapper = None


            def invalidate(self) -> None:
                pass


            def postInvalidate(self) -> None:
                pass


        def _BaseViewWrapper_NULL_VIEW_WRAPPER() -> object:
            return BaseViewWrapper()

        lazy_static(BaseViewWrapper, "NULL_VIEW_WRAPPER", _BaseViewWrapper_NULL_VIEW_WRAPPER)
        return locals()

    jr_module("org.allbinary.android.view.BaseViewWrapper", _jdefine_BaseViewWrapper)

