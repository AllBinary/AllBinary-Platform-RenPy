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
# package tags.transform.info

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in tags.transform.info:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_TransformInfoTableTag():

        from java.lang.JavaRuntimeStatic import java_inherited_overloads
        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from admin.tags.TableTag import TableTag


        @java_inherited_overloads
        class TransformInfoTableTag(TableTag):


            def __init__(self) -> None:
                from taghelpers.transform.info.TransformInfoHelperFactory import TransformInfoHelperFactory
                super().__init__()
                self.setTagHelperFactory(TransformInfoHelperFactory())
        # from taghelpers.transform.info.TransformInfoHelperFactory import TransformInfoHelperFactory
        return locals()

    jr_module("tags.transform.info.TransformInfoTableTag", _jdefine_TransformInfoTableTag)

