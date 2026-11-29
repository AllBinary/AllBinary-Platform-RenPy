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
# package org.allbinary.game.displayable.canvas

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.game.displayable.canvas:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_PopupMenuInterface():



        # Java interface
        class PopupMenuInterface:


            # throws Exception
            def popupMenu(self) -> None:
                raise NotImplementedError()


            def closeMenu(self) -> None:
                raise NotImplementedError()


            # throws Exception
            def toggleMenu(self) -> None:
                raise NotImplementedError()
        return locals()

    jr_module("org.allbinary.game.displayable.canvas.PopupMenuInterface", _jdefine_PopupMenuInterface)

