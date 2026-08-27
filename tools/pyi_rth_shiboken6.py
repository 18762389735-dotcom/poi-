"""Make the bundled PySide6 wheel's shiboken6 DLL discoverable on Windows."""

import os
import sys


_shiboken_dll_dir_handle = None

if sys.platform == "win32" and getattr(sys, "frozen", False):
    shiboken_dir = os.path.join(sys._MEIPASS, "shiboken6")
    if os.path.isdir(shiboken_dir):
        # Keep the handle alive for the whole process; otherwise Windows may
        # remove the directory from the DLL search path when it is collected.
        _shiboken_dll_dir_handle = os.add_dll_directory(shiboken_dir)
        os.environ["PATH"] = shiboken_dir + os.pathsep + os.environ.get("PATH", "")
