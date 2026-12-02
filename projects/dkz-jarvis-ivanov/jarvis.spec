# DkZ JARVIS · PyInstaller-Spec → dist/JARVIS.exe
# -*- mode: python ; coding: utf-8 -*-
from PyInstaller.utils.hooks import collect_submodules

a = Analysis(
    ['launcher.py'],
    pathex=['.'],
    binaries=[],
    datas=[('web', 'web')],                      # Frontend mitbündeln
    hiddenimports=collect_submodules('uvicorn') + collect_submodules('anthropic') + ['jarvis'],
    hookspath=[],
    runtime_hooks=[],
    excludes=[],
)
pyz = PYZ(a.pure)
exe = EXE(
    pyz, a.scripts, a.binaries, a.datas, [],
    name='JARVIS',
    console=True,               # Konsole zeigt Status; Key-Dialog kommt via Tkinter
    icon=None,
    upx=True,
)
