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
# package org.allbinary.midlet

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.midlet:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_MidletCompositeInterface():



        # Java interface
        class MidletCompositeInterface:


            def setMidlet(self, midlet: MIDlet) -> None:
                from javax.microedition.midlet.MIDlet import MIDlet
                raise NotImplementedError()


            def getMidlet(self) -> AllBinaryMidlet:
                raise NotImplementedError()


            def getDisplayable(self) -> Displayable:
                from javax.microedition.lcdui.Displayable import Displayable
                raise NotImplementedError()
        # from javax.microedition.lcdui.Displayable import Displayable
        # from javax.microedition.midlet.MIDlet import MIDlet
        return locals()

    jr_module("org.allbinary.midlet.MidletCompositeInterface", _jdefine_MidletCompositeInterface)

