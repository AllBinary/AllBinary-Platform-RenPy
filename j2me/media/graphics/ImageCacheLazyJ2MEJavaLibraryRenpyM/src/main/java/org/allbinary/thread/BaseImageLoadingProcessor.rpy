# 
# AllBinary Open License Version 1 
# Copyright (c) 2022 AllBinary 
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
# package org.allbinary.thread

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.thread:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_BaseImageLoadingProcessor():

        from java.lang.JavaRuntimeStatic import lazy_static


        class BaseImageLoadingProcessor:
            instance: BaseImageLoadingProcessor = None


            @staticmethod
            def getInstance() -> BaseImageLoadingProcessor:
                return BaseImageLoadingProcessor.instance


            def runTask(self) -> None:
                pass


        def _BaseImageLoadingProcessor_instance() -> object:
            return BaseImageLoadingProcessor()

        lazy_static(BaseImageLoadingProcessor, "instance", _BaseImageLoadingProcessor_instance)
        return locals()

    jr_module("org.allbinary.thread.BaseImageLoadingProcessor", _jdefine_BaseImageLoadingProcessor)

