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

    def _jdefine_ProductListingInterface():



        # Java interface
        class ProductListingInterface:


            # throws Exception
            def generateAll_j0(self) -> str:
                raise NotImplementedError()


            # throws Exception
            def generateAll_j1(self, storeName: str) -> str:
                raise NotImplementedError()

            def generateAll(self, *args):
                implementation = __class__.__dict__.get("generateAll_j" + str(len(args)))
                if implementation is not None: return implementation.__get__(self, __class__)(*args)
                return super().generateAll(*args)
        return locals()

    jr_module("views.admin.inventory.listings.ProductListingInterface", _jdefine_ProductListingInterface)

