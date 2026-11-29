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
# package org.allbinary.data.tables.transform.info

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.data.tables.transform.info:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_TransformInfoEntityBuilder():



        class TransformInfoEntityBuilder:


            @staticmethod
            def getInstance() -> TransformInfoEntity:
                from org.allbinary.data.tables.transform.info.TransformInfoEntityFactory import TransformInfoEntityFactory
                from org.allbinary.logic.visual.transform.info.TransformInfoHttpStoreFactory import TransformInfoHttpStoreFactory
                from org.allbinary.logic.visual.transform.info.objectConfig.TransformInfoObjectConfigAndManipulatorFactory import TransformInfoObjectConfigAndManipulatorFactory
                from org.allbinary.logic.visual.transform.info.objectConfig.generator.TransformInfoObjectConfigGeneratorFactory import TransformInfoObjectConfigGeneratorFactory
                return TransformInfoEntityFactory.getInstance(TransformInfoObjectConfigGeneratorFactory.getInstance(), TransformInfoObjectConfigAndManipulatorFactory.getInstance(), TransformInfoHttpStoreFactory.getInstance())
        # from org.allbinary.logic.visual.transform.info.TransformInfoHttpStoreFactory import TransformInfoHttpStoreFactory
        # from org.allbinary.logic.visual.transform.info.objectConfig.TransformInfoObjectConfigAndManipulatorFactory import TransformInfoObjectConfigAndManipulatorFactory
        # from org.allbinary.logic.visual.transform.info.objectConfig.generator.TransformInfoObjectConfigGeneratorFactory import TransformInfoObjectConfigGeneratorFactory
        return locals()

    jr_module("org.allbinary.data.tables.transform.info.TransformInfoEntityBuilder", _jdefine_TransformInfoEntityBuilder)

