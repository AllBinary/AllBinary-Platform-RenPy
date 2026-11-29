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
# package org.allbinary.game.input

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.game.input:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_PCGameKey():

        from java.lang.JavaRuntimeStatic import java_super_call
        from java.lang.JavaRuntimeStatic import java_inherited_overloads
        from org.allbinary.game.input.Input import Input


        @java_inherited_overloads
        class PCGameKey(Input):


            def __init__(self, keyCode: int, name: str) -> None:
                from org.allbinary.game.input.InputFactory import InputFactory
                super().__init__(keyCode, name)
                id: int = self.getId()
                if id >= 0:
                    InputFactory.getInstance().add(id, self)


            def toString(self) -> str:
                return "PCGameKey: " + java_super_call(super(), "toString")

            def __str__(self) -> str:
                return self.toString()


            @staticmethod
            def getString(keyCode: int) -> str:
                from org.allbinary.game.input.InputFactory import InputFactory
                from org.allbinary.logic.string.StringUtil import StringUtil
                input: Input = InputFactory.getInstance().getInstanceById(keyCode)
                if input is not None:
                    return input.getName()
                else:
                    return StringUtil.getInstance().EMPTY_STRING
        # from org.allbinary.logic.string.StringUtil import StringUtil
        return locals()

    jr_module("org.allbinary.game.input.PCGameKey", _jdefine_PCGameKey)

