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
# package org.allbinary.input.automation.module

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.input.automation.module:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_InputAutomationModuleFactoryInterface():



        class InputAutomationModuleFactoryInterface:


            def getName(self) -> str:
                return None


            def getConfigurationJPanel(self) -> JPanel:
                return None


            def getHelpSet(self) -> HelpSet:
                return None


            # throws Exception
            def getInstance(self) -> RunnableInterface:
                from org.allbinary.thread.RunnableInterface import RunnableInterface
                return None
        # from javax.help.HelpSet import HelpSet
        # from javax.swing.JPanel import JPanel
        # from org.allbinary.thread.RunnableInterface import RunnableInterface
        return locals()

    jr_module("org.allbinary.input.automation.module.InputAutomationModuleFactoryInterface", _jdefine_InputAutomationModuleFactoryInterface)

