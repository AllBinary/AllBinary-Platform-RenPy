# 
# To change this license header, choose License Headers in Project Properties. 
# To change this template file, choose Tools | Templates 
# and open the template in the editor.  
# Generated Code Do Not Modify
# package org.allbinary.game

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.game:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_ChallengerInterface():



        # Java interface
        class ChallengerInterface:


            def setWinner(self, isWinner: bool) -> None:
                raise NotImplementedError()
        return locals()

    jr_module("org.allbinary.game.ChallengerInterface", _jdefine_ChallengerInterface)

