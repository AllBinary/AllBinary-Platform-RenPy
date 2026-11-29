# Generated Code Do Not Modify
# package org.allbinary.game

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.game:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_BasicGameInfoFactory():

        from java.lang.JavaRuntimeStatic import lazy_static


        class BasicGameInfoFactory:
            SINGLETON: BasicGameInfoFactory = None

            def _init_fields(self) -> None:
                if "currentReleaseIndex" not in vars(self): self.currentReleaseIndex: int = 0
                if "currentDestroyIndex" not in vars(self): self.currentDestroyIndex: int = 0
                if "total" not in vars(self): self.total: int = 0


            @staticmethod
            def getInstance() -> BasicGameInfoFactory:
                return BasicGameInfoFactory.SINGLETON


            def __init__(self) -> None:
                __class__._init_fields(self)


            def init(self, total: int) -> None:
                self.currentReleaseIndex = 0
                self.currentDestroyIndex = 0
                self.total = total


            def isPeaked(self) -> bool:
                if self.currentDestroyIndex >= self.total:
                    return True
                else:
                    return False


            def howManyLeft(self) -> int:
                return self.total - self.currentDestroyIndex


        def _BasicGameInfoFactory_SINGLETON() -> object:
            return BasicGameInfoFactory()

        lazy_static(BasicGameInfoFactory, "SINGLETON", _BasicGameInfoFactory_SINGLETON)
        return locals()

    jr_module("org.allbinary.game.BasicGameInfoFactory", _jdefine_BasicGameInfoFactory)

