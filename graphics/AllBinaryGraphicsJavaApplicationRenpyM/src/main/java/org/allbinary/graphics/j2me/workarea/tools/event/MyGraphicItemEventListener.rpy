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
# package org.allbinary.graphics.j2me.workarea.tools.event

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.graphics.j2me.workarea.tools.event:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_MyGraphicItemEventListener():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


        # Java interface
        class MyGraphicItemEventListener:


            def delete(self, evt: MyGraphicItemEvent) -> None:
                raise NotImplementedError()


            # throws Exception
            def duplicate(self, evt: MyGraphicItemEvent) -> None:
                raise NotImplementedError()


            def rotate(self, evt: MyGraphicItemEvent) -> None:
                raise NotImplementedError()


            def highlight(self, evt: MyGraphicItemEvent) -> None:
                raise NotImplementedError()


            def deselect(self, evt: MyGraphicItemEvent) -> None:
                raise NotImplementedError()
        return locals()

    jr_module("org.allbinary.graphics.j2me.workarea.tools.event.MyGraphicItemEventListener", _jdefine_MyGraphicItemEventListener)

