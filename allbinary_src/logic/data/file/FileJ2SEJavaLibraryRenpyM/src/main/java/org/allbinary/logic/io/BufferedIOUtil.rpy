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
# package org.allbinary.logic.io

# Ren'Py script: the Python module of the Java class (Python XSL), defined by allbinary_renpy the first time it is imported
init -100 python in org.allbinary.logic.io:
    from __future__ import annotations
    from allbinary_renpy import jr_module, jr_publish

    def _jdefine_BufferedIOUtil():

        from java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


        class BufferedIOUtil:


            # throws Exception
            @staticmethod
            def copy(backupFile: AbFile, backupFileBak: AbFile) -> None:
                from java.io.BufferedReader import BufferedReader
                from java.io.FileWriter import FileWriter
                from org.allbinary.logic.io.file.AbFile import AbFile
                from org.allbinary.logic.io.file.AbFileNativeUtil import AbFileNativeUtil
                from org.allbinary.logic.string.StringUtil import StringUtil
                line: str = StringUtil.getInstance().EMPTY_STRING
                tmpOut: BufferedWriter = BufferedWriter(FileWriter(AbFileNativeUtil.get(backupFileBak)))
                tmpIn: BufferedReader = BufferedReader(FileReader(AbFileNativeUtil.get(backupFile)))
                while tmpIn.ready():
                    line = tmpIn.readLine()
                    tmpOut.write(line, 0, len(line))
                    tmpOut.newLine()
                tmpOut.flush()
        # from java.io.BufferedReader import BufferedReader
        # from java.io.BufferedWriter import BufferedWriter
        # from java.io.FileReader import FileReader
        # from java.io.FileWriter import FileWriter
        # from org.allbinary.logic.io.file.AbFile import AbFile
        # from org.allbinary.logic.io.file.AbFileNativeUtil import AbFileNativeUtil
        # from org.allbinary.logic.string.StringUtil import StringUtil

        # java.lang classes the module uses (Cython resolves module names when it compiles)
        jr_publish("org.allbinary.logic.io.BufferedIOUtil", locals())
        from java.io.BufferedWriter import BufferedWriter
        jr_publish("org.allbinary.logic.io.BufferedIOUtil", locals())
        from java.io.FileReader import FileReader
        return locals()

    jr_module("org.allbinary.logic.io.BufferedIOUtil", _jdefine_BufferedIOUtil)

