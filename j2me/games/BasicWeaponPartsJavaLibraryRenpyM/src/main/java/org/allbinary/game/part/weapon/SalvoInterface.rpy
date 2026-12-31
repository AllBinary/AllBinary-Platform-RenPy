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
# package org.allbinary.game.part.weapon

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.game.part.weapon:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_SalvoInterface():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


        # Java interface
        class SalvoInterface:


            # throws Exception
            def process(self, allbinaryLayerManager: AllBinaryLayerManager, angle: int, otherAngle: int) -> None:
                from org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
                raise NotImplementedError()


            # throws Exception
            def processScore(self, allbinaryLayerManager: AllBinaryLayerManager, angle: int, otherAngle: int, weaponProperties: WeaponProperties, scoreableInterface: ScoreableInterface) -> None:
                from org.allbinary.game.combat.weapon.WeaponProperties import WeaponProperties
                from org.allbinary.game.score.ScoreableInterface import ScoreableInterface
                from org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
                raise NotImplementedError()
        # from org.allbinary.game.combat.weapon.WeaponProperties import WeaponProperties
        # from org.allbinary.game.score.ScoreableInterface import ScoreableInterface
        # from org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        return locals()

    jr_module("org.allbinary.game.part.weapon.SalvoInterface", _jdefine_SalvoInterface)

