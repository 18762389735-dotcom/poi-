"""Make the bundled PySide6 wheel's shiboken6 DLL discoverable on Windows."""

import os
import sys


_dll_dir_handles = []

if sys.platform == "win32" and getattr(sys, "frozen", False):
    dll_dirs = [
        os.path.join(sys._MEIPASS, "PySide6"),
        os.path.join(sys._MEIPASS, "shiboken6"),
        sys._MEIPASS,
    ]
    existing_dirs = [path for path in dll_dirs if os.path.isdir(path)]
    for path in existing_dirs:
        # Keep each handle alive for the whole process; otherwise Windows may
        # remove the directory from the DLL search path when it is collected.
        _dll_dir_handles.append(os.add_dll_directory(path))
    if existing_dirs:
        os.environ["PATH"] = os.pathsep.join(
            existing_dirs + [os.environ.get("PATH", "")]
        )
