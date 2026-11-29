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
# package org.allbinary.logic.communication.smtp.event.modules.log

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.logic.communication.smtp.event.modules.log:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_LogUserEmailEventListenerModule():

        from org.allbinary.logic.communication.smtp.event.UserEmailEventListenerInterface import UserEmailEventListenerInterface


        class LogUserEmailEventListenerModule(UserEmailEventListenerInterface):

            def _init_fields(self) -> None:
                from org.allbinary.logic.communication.log.LogUtil import LogUtil
                self.logUtil: LogUtil = LogUtil.getInstance()


            def __init__(self) -> None:
                __class__._init_fields(self)


            # throws Exception
            def onEmailSendRequest(self, userEmailInfoEvent: EmailEvent) -> None:
                from org.allbinary.logic.communication.smtp.event.EmailEvent import EmailEvent
                from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
                from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().EMAILLOGGING):
                    message: str = "Logging EmailEvent - Temporary Listener for debugging.\n\n" + str(userEmailInfoEvent)
                    self.logUtil.putF(message, self, "onEmailSendRequest")
        # from org.allbinary.logic.communication.log.LogUtil import LogUtil
        # from org.allbinary.logic.communication.smtp.event.EmailEvent import EmailEvent
        # from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        # from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        return locals()

    jr_module("org.allbinary.logic.communication.smtp.event.modules.log.LogUserEmailEventListenerModule", _jdefine_LogUserEmailEventListenerModule)

