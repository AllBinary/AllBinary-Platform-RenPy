# Generated Code Do Not Modify
# package org.platform

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.platform:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_OpenGLResources():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
        from java.lang.JavaRuntimeStatic import lazy_static


        class OpenGLResources:
            instance: OpenGLResources = None


            @staticmethod
            def getInstance() -> OpenGLResources:
                return OpenGLResources.instance


            def init(self) -> None:
                pass


            def isExcluded(self, name: str) -> bool:
                raise RuntimeError()


            def getIdentifier(self, name: str, defType: str, defPackage: str) -> int:
                raise RuntimeError()


            # throws Exception
            def openRawResource(self, id: int) -> InputStream:
                from java.io.InputStream import InputStream
                raise RuntimeError()


            # throws Exception
            def openRawResourceFromName(self, resourceName: str) -> InputStream:
                from java.io.InputStream import InputStream
                raise RuntimeError()


            # throws Exception
            def getResourceAsStream(self, resourceName: str) -> InputStream:
                from java.io.InputStream import InputStream
                raise RuntimeError()


            def getPackageName(self) -> str:
                raise RuntimeError()
        # from java.io.InputStream import InputStream


        def _OpenGLResources_instance() -> object:
            return OpenGLResources()

        lazy_static(OpenGLResources, "instance", _OpenGLResources_instance)
        return locals()

    jr_module("org.platform.OpenGLResources", _jdefine_OpenGLResources)

