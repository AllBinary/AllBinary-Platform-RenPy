# Generated Code Do Not Modify
# package org.osgi.framework

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.osgi.framework:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_ServiceReference():

        from java.lang.JavaRuntimeStatic import java_inherited_overloads


        # Java interface
        @java_inherited_overloads
        class ServiceReference(object):


            def getProperty(self, key: str) -> object:
                raise NotImplementedError()


            def getPropertyKeys(self) -> list[str]:
                raise NotImplementedError()
        return locals()

    jr_module("org.osgi.framework.ServiceReference", _jdefine_ServiceReference)

