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
# package admin.taghelpers

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in admin.taghelpers:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_BasicTableInterface():



        # Java interface
        class BasicTableInterface:


            # throws Exception
            def drop(self) -> str:
                raise NotImplementedError()


            # throws Exception
            def create(self) -> str:
                raise NotImplementedError()


            # throws Exception
            def restore(self) -> str:
                raise NotImplementedError()


            # throws Exception
            def backup(self) -> str:
                raise NotImplementedError()
        return locals()

    jr_module("admin.taghelpers.BasicTableInterface", _jdefine_BasicTableInterface)

