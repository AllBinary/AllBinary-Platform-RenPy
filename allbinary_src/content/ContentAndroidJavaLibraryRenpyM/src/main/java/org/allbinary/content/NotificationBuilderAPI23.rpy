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
# package org.allbinary.content

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.content:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_NotificationBuilderAPI23():

        import time
        from java.lang.JavaRuntimeStatic import java_inherited_overloads
        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from org.allbinary.content.NotificationBuilder import NotificationBuilder


        @java_inherited_overloads
        class NotificationBuilderAPI23(NotificationBuilder):

            def __init__(self) -> None:
                super().__init__()


            def build(self, context: Context, command: Command, message: str, integer: int, pendingIntent: PendingIntent) -> Parcelable:
                from javax.microedition.lcdui.Command import Command
                from android.app.Notification import Notification
                from android.app.Notification import Notification
                Builder = Notification.Builder
                from android.app.PendingIntent import PendingIntent
                from android.content.Context import Context
                from android.os.Parcelable import Parcelable
                notification: Notification = Builder(context).setSmallIcon(int(integer)).setTicker(message).setWhen(int(time.time() * 1000)).setContentTitle(command.getLabel()).setContentText(message).setContentIntent(pendingIntent).build()
                return notification
        # from javax.microedition.lcdui.Command import Command
        # from android.app.Notification import Notification
        # from android.app.Notification.Builder import Builder
        # from android.app.PendingIntent import PendingIntent
        # from android.content.Context import Context
        # from android.os.Parcelable import Parcelable
        return locals()

    jr_module("org.allbinary.content.NotificationBuilderAPI23", _jdefine_NotificationBuilderAPI23)

