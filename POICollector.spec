# -*- mode: python ; coding: utf-8 -*-


a = Analysis(
    ['run.py'],
    pathex=[],
    binaries=[],
    datas=[
        ('poi_collector/data/poi_types.json', 'poi_collector/data'),
        ('assets', 'assets'),
    ],
    hiddenimports=['shapefile', 'yaml', 'PySide6.QtSvg'],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=['tools/pyi_rth_shiboken6.py'],
    excludes=[],
    noarchive=False,
    optimize=0,
)
# Qt6Core imports the Windows ICU ABI. The global build environment also
# contains Poppler's ICU DLLs, which have the same filenames but incompatible
# exports. Keep the system ICU DLL available instead of bundling the wrong
# copies.
_conflicting_icu_names = {"icuuc.dll", "icudt78.dll"}
a.binaries = [
    entry
    for entry in a.binaries
    if entry[0].replace("\\", "/").rsplit("/", 1)[-1].lower()
    not in _conflicting_icu_names
]

pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='POICollector',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=['assets/logo.ico'],
)
