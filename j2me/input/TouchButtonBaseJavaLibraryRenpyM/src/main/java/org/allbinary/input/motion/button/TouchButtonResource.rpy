# 
# To change this license header, choose License Headers in Project Properties. 
# To change this template file, choose Tools | Templates 
# and open the template in the editor.  
# Generated Code Do Not Modify
# package org.allbinary.input.motion.button

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.input.motion.button:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_TouchButtonResource():



        class TouchButtonResource:

            def _init_fields(self) -> None:
                if "RESOURCE" not in vars(self): self.RESOURCE: str = None
                if "HINT" not in vars(self): self.HINT: str = None


            def __init__(self, resource: str, hint: str) -> None:
                __class__._init_fields(self)
                self.RESOURCE = resource
                self.HINT = hint
        return locals()

    jr_module("org.allbinary.input.motion.button.TouchButtonResource", _jdefine_TouchButtonResource)

