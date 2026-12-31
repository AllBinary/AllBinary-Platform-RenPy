# Generated Code Do Not Modify
# package org.allbinary.logic.control.crypt.file

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.logic.control.crypt.file:
    from __future__ import annotations
    from allbinary_renpy import jr_module

    def _jdefine_CryptFileWriter():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


        class CryptFileWriter:


            def __init__(self, decryptedExtension: str, encryptedExtension: str) -> None:
                pass


            # throws Exception
            def write(self, fileAbPath: AbPath, document: Document) -> None:
                from org.allbinary.logic.io.path.AbPath import AbPath
                from org.w3c.dom.Document import Document
                pass
        # from org.allbinary.logic.io.path.AbPath import AbPath
        # from org.w3c.dom.Document import Document
        return locals()

    jr_module("org.allbinary.logic.control.crypt.file.CryptFileWriter", _jdefine_CryptFileWriter)

