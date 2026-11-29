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
# package org.allbinary.game.score.remote

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.game.score.remote:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_RemoteHighScoresSubmissionProcessorInterface():



        # Java interface
        class RemoteHighScoresSubmissionProcessorInterface:


            def process(self, remoteHighScores: RemoteHighScores, abeClientInformation: AbeClientInformationInterface, highScore: HighScore) -> None:
                from org.allbinary.game.score.HighScore import HighScore
                from org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
                raise NotImplementedError()
        # from org.allbinary.game.score.HighScore import HighScore
        # from org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        return locals()

    jr_module("org.allbinary.game.score.remote.RemoteHighScoresSubmissionProcessorInterface", _jdefine_RemoteHighScoresSubmissionProcessorInterface)

