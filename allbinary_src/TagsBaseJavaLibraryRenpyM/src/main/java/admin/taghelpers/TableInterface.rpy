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

    def _jdefine_TableInterface():

        from java.lang.JavaRuntimeStatic import java_inherited_overloads
        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from java.lang.JavaRuntimeStatic import java_bases
        from admin.taghelpers.BasicTableInterface import BasicTableInterface
        from admin.taghelpers.ModifyTableInterface import ModifyTableInterface


        # Java interface
        @java_inherited_overloads
        class TableInterface(*java_bases(BasicTableInterface, ModifyTableInterface)):
            pass
        return locals()

    jr_module("admin.taghelpers.TableInterface", _jdefine_TableInterface)

