# Generated Code Do Not Modify
# package org.allbinary.game.input

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.game.input:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_ActivityFractureControllerUtilFactory():



        class ActivityFractureControllerUtilFactory:


            @staticmethod
            def getInstance() -> AndroidKeyFactory:
                from org.allbinary.game.input.AndroidAPI12KeyFactory import AndroidAPI12KeyFactory
                from org.allbinary.game.input.AndroidAPI9KeyFactory import AndroidAPI9KeyFactory
                from org.allbinary.game.input.AndroidAPI1KeyFactory import AndroidAPI1KeyFactory
                from org.allbinary.android.AndroidInfoFactory import AndroidInfoFactory
                SDK_VERSION: int = AndroidInfoFactory.getInstance().getVersion()
                if SDK_VERSION <= 8:
                    return AndroidAPI1KeyFactory.getInstance()
                elif SDK_VERSION <= 11:
                    return AndroidAPI9KeyFactory.getInstance()
                else:
                    return AndroidAPI12KeyFactory.getAPI12Instance()
        # from org.allbinary.android.AndroidInfoFactory import AndroidInfoFactory
        return locals()

    jr_module("org.allbinary.game.input.ActivityFractureControllerUtilFactory", _jdefine_ActivityFractureControllerUtilFactory)

