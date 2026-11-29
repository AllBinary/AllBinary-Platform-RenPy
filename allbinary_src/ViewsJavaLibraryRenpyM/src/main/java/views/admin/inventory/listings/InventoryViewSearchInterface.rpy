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
# package views.admin.inventory.listings

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in views.admin.inventory.listings:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_InventoryViewSearchInterface():



        # Java interface
        class InventoryViewSearchInterface:


            # throws Exception
            def searchSingleStaticPage(self) -> str:
                raise NotImplementedError()


            # throws Exception
            def searchSingleDynamicPage(self) -> str:
                raise NotImplementedError()


            # throws Exception
            def search(self) -> list[str]:
                raise NotImplementedError()


            # throws Exception
            def getProduct(self, product: str) -> str:
                raise NotImplementedError()
        return locals()

    jr_module("views.admin.inventory.listings.InventoryViewSearchInterface", _jdefine_InventoryViewSearchInterface)

