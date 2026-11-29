# 
# To change this license header, choose License Headers in Project Properties. 
# To change this template file, choose Tools | Templates 
# and open the template in the editor.  
# Generated Code Do Not Modify
# package org.allbinary.input.automation.actions.script

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.input.automation.actions.script:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_JTreeInterfaceFactory():

        from java.lang.JavaRuntimeStatic import lazy_static


        class JTreeInterfaceFactory:
            instance: JTreeInterfaceFactory = None

            def _init_fields(self) -> None:
                if "jTreeInterface" not in vars(self): self.jTreeInterface: JTreeInterface = None

            def __init__(self) -> None:
                __class__._init_fields(self)


            @staticmethod
            def getInstance() -> JTreeInterfaceFactory:
                return JTreeInterfaceFactory.instance


            def set(self, jTreeInterface: JTreeInterface) -> None:
                self.jTreeInterface = jTreeInterface


            def getJTreeInterface(self) -> JTreeInterface:
                return self.jTreeInterface


        def _JTreeInterfaceFactory_instance() -> object:
            return JTreeInterfaceFactory()

        lazy_static(JTreeInterfaceFactory, "instance", _JTreeInterfaceFactory_instance)
        return locals()

    jr_module("org.allbinary.input.automation.actions.script.JTreeInterfaceFactory", _jdefine_JTreeInterfaceFactory)

