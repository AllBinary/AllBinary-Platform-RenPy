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
# package org.allbinary.game.health

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.game.health:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_HealthBarTwodAnimation():

        from java.lang.JavaRuntimeStatic import java_inherited_overloads
        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from org.allbinary.game.health.HealthBarAnimation import HealthBarAnimation


        @java_inherited_overloads
        class HealthBarTwodAnimation(HealthBarAnimation):


            def __init__(self, layerInterface: AllBinaryLayer, location: int) -> None:
                from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
                super().__init__(layerInterface, location)


            def paintXY(self, graphics: Graphics, x: int, y: int) -> None:
                from javax.microedition.lcdui.Graphics import Graphics
                ax: int = self.allbinaryLayer.getViewPosition().getX()
                self.basicSetColorUtil.setBasicColorP3(graphics, self.basicColor, self.colorP)
                graphics.fillRect(ax, self.getY() - 1, self.x2, self.thickness)
        # from javax.microedition.lcdui.Graphics import Graphics
        # from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        return locals()

    jr_module("org.allbinary.game.health.HealthBarTwodAnimation", _jdefine_HealthBarTwodAnimation)

