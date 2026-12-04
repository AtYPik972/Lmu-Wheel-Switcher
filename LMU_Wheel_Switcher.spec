# -*- mode: python ; coding: utf-8 -*-
from pathlib import Path

block_cipher = None
APP_DIR = Path(SPECPATH)

a = Analysis(
    [str(APP_DIR / "lmu_wheel_switcher.pyw")],
    pathex=[str(APP_DIR)],
    binaries=[],
    datas=[(str(APP_DIR / "icone.ico"), ".")],
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)
pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name="LMU Wheel Switcher",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,          # UPX désactivé : moins de faux positifs antivirus
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,      # pas de fenêtre noire
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=str(APP_DIR / "icone.ico"),
)