# Generated Code Do Not Modify
# package org.osgi.framework

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.osgi.framework:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_ServiceRegistration():



        # Java interface
        class ServiceRegistration:


            def getReference(self) -> ServiceReference:
                raise NotImplementedError()
        return locals()

    jr_module("org.osgi.framework.ServiceRegistration", _jdefine_ServiceRegistration)

