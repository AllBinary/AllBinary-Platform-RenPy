# Generated Code Do Not Modify
# package org.osgi.framework

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.osgi.framework:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_Bundle():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


        # Java interface
        class Bundle:


            def getSymbolicName(self) -> str:
                raise NotImplementedError()


            # throws BundleException
            def start_j0(self) -> None:
                raise NotImplementedError()


            # throws BundleException
            def start_j1(self, options: int) -> None:
                raise NotImplementedError()

            def start(self, *args):
                implementation = __class__.__dict__.get("start_j" + str(len(args)))
                if implementation is not None: return implementation.__get__(self, __class__)(*args)
                return super().start(*args)
        return locals()

    jr_module("org.osgi.framework.Bundle", _jdefine_Bundle)

