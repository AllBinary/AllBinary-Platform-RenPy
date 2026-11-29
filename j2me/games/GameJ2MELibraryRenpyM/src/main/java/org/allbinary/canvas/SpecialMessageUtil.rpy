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
# package org.allbinary.canvas

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.canvas:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_SpecialMessageUtil():

        from java.lang.JavaRuntimeStatic import lazy_static


        class SpecialMessageUtil:
            SINGLETON: SpecialMessageUtil = None


            @staticmethod
            def getInstance() -> SpecialMessageUtil:
                return SpecialMessageUtil.SINGLETON


            def get(self) -> str:
                from org.allbinary.canvas.GameStatisticsFactory import GameStatisticsFactory
                from org.allbinary.game.configuration.feature.Features import Features
                from org.allbinary.graphics.opengles.OpenGLFeatureFactory import OpenGLFeatureFactory
                from org.allbinary.logic.string.StringMaker import StringMaker
                from org.allbinary.string.CommonSeps import CommonSeps
                from org.allbinary.system.Memory import Memory
                stringBuffer: StringMaker = StringMaker()
                stringBuffer.append(Memory.getInfo())
                stringBuffer.append(CommonSeps.getInstance().SPACE)
                stringBuffer.append(str(GameStatisticsFactory.getInstance()))
                stringBuffer.append(CommonSeps.getInstance().SPACE)
                stringBuffer.append(" Option: ")
                if Features.getInstance().isDefault(OpenGLFeatureFactory.getInstance().OPENGL_AUTO_SELECT):
                    stringBuffer.append(OpenGLFeatureFactory.getInstance().OPENGL_AUTO_SELECT.getName())
                else:
                    stringBuffer.append(OpenGLFeatureFactory.getInstance().OPENGL_MINIMUM.getName())
                return str(stringBuffer)
        # from org.allbinary.game.configuration.feature.Features import Features
        # from org.allbinary.graphics.opengles.OpenGLFeatureFactory import OpenGLFeatureFactory
        # from org.allbinary.logic.string.StringMaker import StringMaker
        # from org.allbinary.string.CommonSeps import CommonSeps
        # from org.allbinary.system.Memory import Memory


        def _SpecialMessageUtil_SINGLETON() -> object:
            return SpecialMessageUtil()

        lazy_static(SpecialMessageUtil, "SINGLETON", _SpecialMessageUtil_SINGLETON)
        return locals()

    jr_module("org.allbinary.canvas.SpecialMessageUtil", _jdefine_SpecialMessageUtil)

