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
# package org.allbinary.gui.dialog

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.gui.dialog:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_ExitCloseListener():

        import sys
        from org.allbinary.gui.dialog.CloseJDialogListenerInterface import CloseJDialogListenerInterface


        class ExitCloseListener(CloseJDialogListenerInterface):


            def __init__(self) -> None:
                pass


            def onClose(self) -> None:
                __import__("java.lang.System", fromlist=["System"]).System.exit(-1)
        return locals()

    jr_module("org.allbinary.gui.dialog.ExitCloseListener", _jdefine_ExitCloseListener)

