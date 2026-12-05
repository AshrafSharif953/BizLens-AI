"""Start Rasdix as a desktop app.

Double-click Rasdix.exe: the app opens in your browser on this machine and everything stays
local. No internet, no account, no server. Close the window to stop it.
"""
from __future__ import annotations

import os
import socket
import sys
import threading
import time
import webbrowser
from pathlib import Path


def root() -> Path:
    if getattr(sys, "frozen", False):
        return Path(getattr(sys, "_MEIPASS", Path(sys.executable).parent))
    return Path(__file__).resolve().parent


def data_dir() -> Path:
    """Saved projects and sources: next to the exe when it is writable, else the user's app data."""
    home = Path(os.environ.get("LOCALAPPDATA") or Path.home())
    for base in (Path(sys.executable).parent, home / "Rasdix"):
        try:
            base.mkdir(parents=True, exist_ok=True)
            probe = base / ".write-test"
            probe.write_text("ok", encoding="utf-8")
            probe.unlink()
            return base / "data"
        except Exception:
            continue
    return home / "Rasdix" / "data"


def free_port(start: int = 8501) -> int:
    for port in range(start, start + 40):
        with socket.socket() as s:
            try:
                s.bind(("127.0.0.1", port))
                return port
            except OSError:
                continue
    return start


def open_when_ready(port: int) -> None:
    for _ in range(120):
        with socket.socket() as s:
            if s.connect_ex(("127.0.0.1", port)) == 0:
                break
        time.sleep(0.5)
    try:
        webbrowser.open(f"http://127.0.0.1:{port}/")
    except Exception:
        pass


def main() -> int:
    if sys.stdout is None:
        sys.stdout = open(os.devnull, "w", encoding="utf-8")
    if sys.stderr is None:
        sys.stderr = open(os.devnull, "w", encoding="utf-8")

    base = root()
    data = data_dir()
    os.environ.setdefault("RASDIX_PROJECTS", str(data / "projects"))
    os.environ.setdefault("RASDIX_SOURCES", str(data / "sources.json"))
    os.environ.setdefault("STREAMLIT_BROWSER_GATHER_USAGE_STATS", "false")
    os.environ.setdefault("STREAMLIT_GLOBAL_DEVELOPMENT_MODE", "false")

    port = free_port()
    app = base / "app.py"
    sys.argv = [
        "streamlit", "run", str(app),
        "--server.headless=true",
        "--server.port", str(port),
        "--server.address", "127.0.0.1",
        "--server.maxUploadSize", "25",
        "--server.enableXsrfProtection", "true",
        "--server.enableStaticServing", "true",
        "--browser.gatherUsageStats", "false",
        "--client.toolbarMode", "minimal",
        "--global.developmentMode", "false",
        "--theme.primaryColor", "#2F80ED",
        "--theme.backgroundColor", "#F5F8FC",
        "--theme.secondaryBackgroundColor", "#FFFFFF",
        "--theme.textColor", "#0B1F3A",
        "--theme.font", "sans serif",
    ]
    threading.Thread(target=open_when_ready, args=(port,), daemon=True).start()
    from streamlit.web import cli as stcli
    try:
        stcli.main()
    except SystemExit:
        return 0
    except Exception as exc:  # keep the window open long enough to read the error
        print("Rasdix could not start:", exc)
        try:
            input("Press Enter to close...")
        except Exception:
            pass
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
