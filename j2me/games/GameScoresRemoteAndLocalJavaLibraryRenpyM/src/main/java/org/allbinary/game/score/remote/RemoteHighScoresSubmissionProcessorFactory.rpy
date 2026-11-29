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

    def _jdefine_RemoteHighScoresSubmissionProcessorFactory():

        from java.lang.JavaRuntimeStatic import lazy_static


        class RemoteHighScoresSubmissionProcessorFactory:
            SINGLETON: RemoteHighScoresSubmissionProcessorInterface = None


            @staticmethod
            def getInstance() -> RemoteHighScoresSubmissionProcessorInterface:
                return RemoteHighScoresSubmissionProcessorFactory.SINGLETON


        def _RemoteHighScoresSubmissionProcessorFactory_SINGLETON() -> object:
            from org.allbinary.game.score.remote.RemoteHighScoresSubmissionProcessor import RemoteHighScoresSubmissionProcessor
            return RemoteHighScoresSubmissionProcessor()

        lazy_static(RemoteHighScoresSubmissionProcessorFactory, "SINGLETON", _RemoteHighScoresSubmissionProcessorFactory_SINGLETON)
        return locals()

    jr_module("org.allbinary.game.score.remote.RemoteHighScoresSubmissionProcessorFactory", _jdefine_RemoteHighScoresSubmissionProcessorFactory)

