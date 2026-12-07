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
    from allbinary_renpy import jr_module, jr_publish

    def _jdefine_BasicWeaponPartCircularPool():

        import threading
        from java.lang.JavaRuntimeStatic import lazy_static


        class BasicWeaponPartCircularPool:
            NULL_BASIC_WEAPON_PART_CIRCULAR_POOL: BasicWeaponPartCircularPool = None
            _lock = threading.RLock()

            def _init_fields(self) -> None:
                self.basicWeaponPart: BasicWeaponPart = BasicWeaponPart.NULL_BASIC_WEAPON_PART

            def __init__(self) -> None:
                __class__._init_fields(self)


            # throws Exception
            def init(self, basicWeaponPartFactoryInterface: BasicWeaponPartFactoryInterface) -> None:
                self.basicWeaponPart = basicWeaponPartFactoryInterface.getInstance()


            # throws Exception
            def getInstance(self, sourceLayerInterface: AllBinaryLayer, weaponProperties: WeaponProperties, scoreableInterface: ScoreableInterface, relativeRelationship: RelativeRelationship) -> BasicWeaponPart:
                with self._lock:
                    return __class__.__dict__["_getInstance_unlocked"].__get__(self, __class__)(sourceLayerInterface, weaponProperties, scoreableInterface, relativeRelationship)

            def _getInstance_unlocked(self, sourceLayerInterface: AllBinaryLayer, weaponProperties: WeaponProperties, scoreableInterface: ScoreableInterface, relativeRelationship: RelativeRelationship) -> BasicWeaponPart:
                from org.allbinary.game.combat.weapon.WeaponProperties import WeaponProperties
                from org.allbinary.game.score.ScoreableInterface import ScoreableInterface
                from org.allbinary.graphics.RelativeRelationship import RelativeRelationship
                from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
                self.basicWeaponPart.init(sourceLayerInterface, weaponProperties, scoreableInterface, relativeRelationship)
                return self.basicWeaponPart
        # from org.allbinary.game.combat.weapon.WeaponProperties import WeaponProperties
        # from org.allbinary.game.score.ScoreableInterface import ScoreableInterface
        # from org.allbinary.graphics.RelativeRelationship import RelativeRelationship
        # from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        jr_publish("org.allbinary.game.part.weapon.BasicWeaponPartCircularPool", locals())
        from org.allbinary.game.part.weapon.BasicWeaponPart import BasicWeaponPart


        def _BasicWeaponPartCircularPool_NULL_BASIC_WEAPON_PART_CIRCULAR_POOL() -> object:
            return BasicWeaponPartCircularPool()

        lazy_static(BasicWeaponPartCircularPool, "NULL_BASIC_WEAPON_PART_CIRCULAR_POOL", _BasicWeaponPartCircularPool_NULL_BASIC_WEAPON_PART_CIRCULAR_POOL)
        return locals()

    jr_module("org.allbinary.game.part.weapon.BasicWeaponPartCircularPool", _jdefine_BasicWeaponPartCircularPool)

