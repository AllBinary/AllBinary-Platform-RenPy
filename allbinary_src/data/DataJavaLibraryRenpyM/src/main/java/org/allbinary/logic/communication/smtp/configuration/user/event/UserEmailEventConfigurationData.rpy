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
# package org.allbinary.logic.communication.smtp.configuration.user.event

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.logic.communication.smtp.configuration.user.event:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_UserEmailEventConfigurationData():



        class UserEmailEventConfigurationData:
            NAME: str = "EMAIL_EVENT_CONFIGURATION_NAME"
            LISTENER_CLASSPATH: str = "EMAIL_EVENT_CONFIGURATION_LISTENER_CLASSPATH"


            def __init__(self) -> None:
                pass
        return locals()

    jr_module("org.allbinary.logic.communication.smtp.configuration.user.event.UserEmailEventConfigurationData", _jdefine_UserEmailEventConfigurationData)

