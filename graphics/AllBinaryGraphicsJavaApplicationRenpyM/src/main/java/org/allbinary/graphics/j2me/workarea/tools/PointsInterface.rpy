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
# package org.allbinary.graphics.j2me.workarea.tools

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.graphics.j2me.workarea.tools:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_PointsInterface():



        # Java interface
        class PointsInterface:


            def getPoints(self) -> BasicArrayList:
                from org.allbinary.util.BasicArrayList import BasicArrayList
                raise NotImplementedError()


            def addPoints(self, vector: BasicArrayList) -> None:
                from org.allbinary.util.BasicArrayList import BasicArrayList
                raise NotImplementedError()
        # from org.allbinary.util.BasicArrayList import BasicArrayList
        return locals()

    jr_module("org.allbinary.graphics.j2me.workarea.tools.PointsInterface", _jdefine_PointsInterface)

