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
# package tags

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in tags:
    from __future__ import annotations
    from allbinary_renpy import jr_module, jr_publish

    def _jdefine_CommandTag():

        from java.lang.JavaRuntimeStatic import java_inherited_overloads
        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from tags.CustomTagSupport import CustomTagSupport


        @java_inherited_overloads
        class CommandTag(CustomTagSupport):
            def _java_defaults(self):
                vars(self).setdefault("tagStrings", None)
                vars(self).setdefault("command", None)

            def _init_fields(self) -> None:
                self.tagStrings: TagStrings = TagStrings.getInstance()
                if "command" not in vars(self): self.command: str = None


            def __init__(self) -> None:
                __class__._java_defaults(self)
                super().__init__()
                __class__._init_fields(self)


            def setCommand(self, command: str) -> None:
                self.command = command


            def getCommand(self) -> str:
                return self.command
        jr_publish("tags.CommandTag", locals())
        from tags.TagStrings import TagStrings
        return locals()

    jr_module("tags.CommandTag", _jdefine_CommandTag)

