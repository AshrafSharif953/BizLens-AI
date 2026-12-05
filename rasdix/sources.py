"""Data sources that work without the internet: a file, a folder that files land in, a local SQLite database.

Everything here reads from this machine. There is no network call anywhere in this module, and the
SQLite connection is opened read-only, so a pasted query can never change the database.
"""
from __future__ import annotations

import hashlib
import json
import os
import sqlite3
import time
from pathlib import Path

import pandas as pd

from . import loader

KINDS = ("file", "folder", "sqlite")
EXTS = (".csv", ".xlsx", ".xlsm", ".tsv", ".txt")
MAX_BYTES = loader.MAX_BYTES
_WRITE_WORDS = ("insert", "update", "delete", "drop", "alter", "attach", "detach", "pragma",
                "vacuum", "truncate")


def _file() -> Path:
    env = os.environ.get("RASDIX_SOURCES")
    if env:
        return Path(env)
    return Path(__file__).resolve().parent.parent / "data" / "sources.json"


def _read() -> list[dict]:
    path = _file()
    if not path.exists():
        return []
    try:
        rows = json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return []
    return [r for r in rows if isinstance(r, dict) and r.get("kind") in KINDS] if isinstance(rows, list) else []


def _write(rows: list[dict]) -> None:
    path = _file()
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
    try:
        os.chmod(tmp, 0o600)
    except OSError:
        pass
    tmp.replace(path)


def _id(kind: str, path: str, query: str | None) -> str:
    return hashlib.sha1(f"{kind}|{path}|{query or ''}".encode("utf-8")).hexdigest()[:10]


def list_sources() -> list[dict]:
    return _read()


def add(kind: str, path: str, query: str | None = None, label: str = "") -> dict:
    """Save a source. Raises ValueError with a message key the page translates."""
    if kind not in KINDS:
        raise ValueError("bad_kind")
    p = str(path or "").strip()
    if not p:
        raise ValueError("no_path")
    target = Path(p).expanduser()
    if kind in ("file", "folder"):
        if not target.exists():
            raise ValueError("missing_path")
        if kind == "file" and target.suffix.lower() not in EXTS:
            raise ValueError("bad_type")
        if kind == "folder" and not target.is_dir():
            raise ValueError("not_a_folder")
    if kind == "sqlite" and not target.is_file():
        raise ValueError("missing_path")
    q = (query or "").strip() or None
    if kind == "sqlite":
        if not q:
            raise ValueError("no_query")
        if not _is_select(q):
            raise ValueError("write_query")
    rec = {"id": _id(kind, str(target), q), "kind": kind, "path": str(target), "query": q,
           "label": (label or "").strip() or target.name, "added_at": time.strftime("%Y-%m-%d %H:%M"),
           "last_read": None, "last_rows": None}
    rows = [r for r in _read() if r.get("id") != rec["id"]]
    rows.append(rec)
    _write(rows)
    return rec


def remove(sid: str) -> bool:
    rows = _read()
    keep = [r for r in rows if r.get("id") != sid]
    if len(keep) == len(rows):
        return False
    _write(keep)
    return True


def _is_select(q: str) -> bool:
    low = q.strip().lower().rstrip(";").strip()
    if not (low.startswith("select") or low.startswith("with")):
        return False
    words = set(low.replace("\n", " ").replace("(", " ").replace(")", " ").split())
    return not (words & set(_WRITE_WORDS))


def _newest(folder: Path) -> Path | None:
    files = [p for p in folder.iterdir() if p.is_file() and p.suffix.lower() in EXTS]
    return max(files, key=lambda p: p.stat().st_mtime) if files else None


def read_source(rec: dict) -> tuple[pd.DataFrame | None, str | None]:
    """(frame, error key). Never raises: the page shows the error instead of a stack trace."""
    kind = rec.get("kind")
    target = Path(str(rec.get("path") or ""))
    try:
        if kind == "file":
            if not target.is_file():
                return None, "missing_path"
            if target.stat().st_size > MAX_BYTES:
                return None, "too_big"
            return loader.load_bytes(target.name, target.read_bytes()).df, None
        if kind == "folder":
            if not target.is_dir():
                return None, "missing_path"
            newest = _newest(target)
            if newest is None:
                return None, "empty_folder"
            if newest.stat().st_size > MAX_BYTES:
                return None, "too_big"
            return loader.load_bytes(newest.name, newest.read_bytes()).df, None
        if kind == "sqlite":
            if not target.is_file():
                return None, "missing_path"
            q = rec.get("query") or ""
            if not _is_select(q):
                return None, "write_query"
            con = sqlite3.connect(f"file:{target}?mode=ro", uri=True)
            try:
                df = pd.read_sql_query(q, con)
            finally:
                con.close()
            return df, None
    except loader.LoadError as e:
        return None, e.key
    except (sqlite3.Error, pd.errors.DatabaseError):
        return None, "bad_query"
    except Exception:
        return None, "read_error"
    return None, "bad_kind"


def refresh(sid: str) -> tuple[dict | None, pd.DataFrame | None, str | None]:
    """Re-read a saved source and remember when it was read and how many rows came back."""
    rows = _read()
    rec = next((r for r in rows if r.get("id") == sid), None)
    if rec is None:
        return None, None, "not_found"
    df, err = read_source(rec)
    rec["last_read"] = time.strftime("%Y-%m-%d %H:%M")
    rec["last_rows"] = int(len(df)) if df is not None else None
    _write(rows)
    return rec, df, err
