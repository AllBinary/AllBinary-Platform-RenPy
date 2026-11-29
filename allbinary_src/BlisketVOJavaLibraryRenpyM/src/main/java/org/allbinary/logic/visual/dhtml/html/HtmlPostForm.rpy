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
# package org.allbinary.logic.visual.dhtml.html

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.logic.visual.dhtml.html:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_HtmlPostForm():

        from java.lang.JavaRuntimeStatic import java_inherited_overloads
        from org.allbinary.logic.visual.dhtml.html.HtmlForm import HtmlForm


        @java_inherited_overloads
        class HtmlPostForm(HtmlForm):


            def __init__(self, action: str) -> None:
                super().__init__(action)
                self.setPost()
        return locals()

    jr_module("org.allbinary.logic.visual.dhtml.html.HtmlPostForm", _jdefine_HtmlPostForm)

