# Generated Code Do Not Modify
# package org.osgi.framework

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.osgi.framework:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_InvalidSyntaxException():

        from java.lang.JavaRuntimeStatic import java_inherited_overloads


        @java_inherited_overloads
        class InvalidSyntaxException(Exception):

            def __init__(self) -> None:
                super().__init__()
            pass
        return locals()

    jr_module("org.osgi.framework.InvalidSyntaxException", _jdefine_InvalidSyntaxException)

