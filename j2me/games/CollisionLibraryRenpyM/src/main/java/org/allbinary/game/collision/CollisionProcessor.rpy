# Generated Code Do Not Modify
# package org.allbinary.game.collision

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.game.collision:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_CollisionProcessor():



        class CollisionProcessor:


            def isCollision(self, myLayer: AllBinaryLayer, myLayer2: AllBinaryLayer) -> bool:
                from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
                return False
        # from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        return locals()

    jr_module("org.allbinary.game.collision.CollisionProcessor", _jdefine_CollisionProcessor)

