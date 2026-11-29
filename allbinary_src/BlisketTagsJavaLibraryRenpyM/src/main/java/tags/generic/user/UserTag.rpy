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
# package tags.generic.user

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in tags.generic.user:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_UserTag():

        from java.lang.JavaRuntimeStatic import java_super_call
        from java.lang.JavaRuntimeStatic import java_inherited_overloads
        from tags.StoreValidationTransformTag import StoreValidationTransformTag


        @java_inherited_overloads
        class UserTag(StoreValidationTransformTag):
            def _java_defaults(self):
                vars(self).setdefault("role", None)

            def _init_fields(self) -> None:
                if "role" not in vars(self): self.role: str = None


            def __init__(self) -> None:
                __class__._java_defaults(self)
                super().__init__()
                __class__._init_fields(self)


            def setRole(self, value: str) -> None:
                from org.allbinary.business.user.role.UserRoleData import UserRoleData
                self.role = value
                self.getPropertiesHashMap().put(UserRoleData.NAME, self.role)


            # throws JspTagException
            def doStartTag(self) -> int:
                from org.allbinary.logic.communication.http.request.AbResponseHandler import AbResponseHandler
                from org.allbinary.globals.GLOBALS2 import GLOBALS2
                try:
                    if self.getCommand() is not None:
                        if self.getCommand().compareTo(GLOBALS2.EDIT + GLOBALS2.EDIT) == 0:
                            self.setName("Edit Session Validation User View - i.e. User Profile Edit")
                            self.setObjectFile("views.generic.user.EditValidationView")
                        if self.getCommand().compareTo(GLOBALS2.NEW) == 0:
                            self.setName("New User View")
                            self.setObjectFile("views.generic.user.NewUserView")
                        elif self.getCommand().compareTo(self.commonStrings.INSERT) == 0:
                            self.setName("Add Validation User View")
                            self.setObjectFile("views.generic.user.AddValidationUserView")
                        elif self.getCommand().compareTo(GLOBALS2.VIEW) == 0:
                            self.setName("Validation User View")
                            self.setObjectFile("views.generic.user.ViewValidationUserView")
                        elif self.getCommand().compareTo(GLOBALS2.EDIT) == 0:
                            self.setName("Validation User View")
                            self.setObjectFile("views.generic.user.EditValidationUserView")
                        elif self.getCommand().compareTo(self.commonStrings.UPDATE) == 0:
                            self.setName("Update Validation User View")
                            self.setObjectFile("views.generic.user.UpdateValidationUserView")
                        elif self.getCommand().compareTo(self.commonStrings.DELETE) == 0:
                            self.setName("Delete Validation User View")
                            self.setObjectFile("views.generic.user.DeleteValidationUserView")
                        elif self.getCommand().compareTo(GLOBALS2.BACKUP) == 0:
                            raise Exception("View not implemented")
                        elif self.getCommand().compareTo(GLOBALS2.RESTORE) == 0:
                            raise Exception("View not implemented")
                        elif self.getCommand().compareTo(self.commonStrings.DROP) == 0:
                            raise Exception("View not implemented")
                        elif self.getCommand().compareTo(self.commonStrings.CREATE) == 0:
                            raise Exception("View not implemented")
                        else:
                            raise Exception("No Such View Command: " + str(self.getCommand()))
                        return java_super_call(super(), "doStartTag")
                    raise Exception("Command Null")
                except Exception as e:
                    AbResponseHandler.sendJspTagRedirect(self.pageContext, e)
                    return self.SKIP_BODY
        # from javax.servlet.jsp.JspTagException import JspTagException
        # from org.allbinary.business.user.role.UserRoleData import UserRoleData
        # from org.allbinary.logic.communication.http.request.AbResponseHandler import AbResponseHandler
        # from org.allbinary.globals.GLOBALS2 import GLOBALS2
        return locals()

    jr_module("tags.generic.user.UserTag", _jdefine_UserTag)

