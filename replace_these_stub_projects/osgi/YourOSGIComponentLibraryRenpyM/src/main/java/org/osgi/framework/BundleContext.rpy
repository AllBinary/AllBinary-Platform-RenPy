# Generated Code Do Not Modify
# package org.osgi.framework

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.osgi.framework:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_BundleContext():



        # Java interface
        class BundleContext:


            def getBundles(self) -> list[Bundle]:
                raise NotImplementedError()


            # throws BundleException
            def installBundle(self, location: str) -> Bundle:
                raise NotImplementedError()


            def registerService(self, clazz: str, service: object, properties: Dictionary) -> ServiceRegistration:
                raise NotImplementedError()


            def getService(self, reference: ServiceReference) -> object:
                raise NotImplementedError()


            # throws InvalidSyntaxException
            def getServiceReferences(self, clazz: str, filter: str) -> list[ServiceReference]:
                raise NotImplementedError()


            def getServiceReference(self, clazz: str) -> ServiceReference:
                raise NotImplementedError()
        # from java.util.Dictionary import Dictionary
        return locals()

    jr_module("org.osgi.framework.BundleContext", _jdefine_BundleContext)

