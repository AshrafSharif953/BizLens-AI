# -*- mode: python ; coding: utf-8 -*-
"""PyInstaller recipe for the Windows build (Rasdix.exe).

Built on GitHub Actions on windows-latest; see .github/workflows/build-windows.yml.
One folder, not one file: Streamlit ships a lot of small data files and a single
self-extracting exe is slow to start and easy to break with antivirus.
"""
import os
from PyInstaller.utils.hooks import collect_all, copy_metadata

datas = [
    ("app.py", "."),
    ("docs", "docs"),
    ("static", "static"),
    ("assets", "assets"),
    (".streamlit", ".streamlit"),
]
for name in os.listdir("data"):
    full = os.path.join("data", name)
    if name in ("projects", "audit.jsonl", "sources.json") or name.startswith("secret"):
        continue
    datas.append((full, "data"))

binaries = []
hiddenimports = []
for pkg in ("streamlit", "plotly", "altair", "pyarrow", "duckdb", "sklearn",
            "reportlab", "openpyxl", "arabic_reshaper", "bidi", "sqlalchemy",
            "pandas", "numpy", "PIL"):
    try:
        d, b, h = collect_all(pkg)
    except Exception:
        continue
    datas += d
    binaries += b
    hiddenimports += h

hiddenimports += [
    "rasdix", "rasdix.loader", "rasdix.sources", "rasdix.store", "rasdix.reports",
    "rasdix.dashboards", "rasdix.autodash", "rasdix.filters", "rasdix.theme",
    "rasdix.schema", "rasdix.clean", "rasdix.insight", "rasdix.charts", "rasdix.i18n",
    "streamlit.web.cli", "streamlit.runtime.scriptrunner.magic_funcs",
    "streamlit.web.bootstrap",
]
for meta in ("streamlit", "plotly", "pandas", "numpy", "duckdb", "altair", "pyarrow"):
    try:
        datas += copy_metadata(meta)
    except Exception:
        pass

a = Analysis(
    ["run_rasdix.py"],
    pathex=[os.path.abspath(".")],
    binaries=binaries,
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    runtime_hooks=[],
    excludes=["tkinter", "matplotlib.tests", "pytest", "tests"],
    noarchive=False,
)
pyz = PYZ(a.pure)
exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name="Rasdix",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    console=False,
    icon="assets/rasdix.ico" if os.path.exists("assets/rasdix.ico") else None,
)
coll = COLLECT(exe, a.binaries, a.datas, strip=False, upx=False, name="Rasdix")
