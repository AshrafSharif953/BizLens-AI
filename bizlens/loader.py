"""Safe file loading. Files are parsed as data only; nothing inside them is ever executed."""
from __future__ import annotations

import csv
import io
from dataclasses import dataclass

import pandas as pd

MAX_BYTES = 25 * 1024 * 1024
MAX_ROWS = 500_000
ALLOWED = {".csv", ".xlsx", ".xlsm", ".tsv", ".txt"}
BLOCKED_HINT = {".xls": "xls_old", ".xlsb": "xlsb", ".ods": "ods", ".json": "other", ".pdf": "other", ".exe": "other",
                ".zip": "other", ".py": "other", ".js": "other"}


class LoadError(Exception):
    """Raised with a message key that the UI translates."""

    def __init__(self, key: str, **kw):
        super().__init__(key)
        self.key = key
        self.kw = kw


@dataclass
class LoadedFile:
    name: str
    df: pd.DataFrame
    sheet: str | None = None
    sheets: list[str] | None = None
    encoding: str | None = None


def _ext(name: str) -> str:
    return ("." + name.rsplit(".", 1)[-1].lower()) if "." in name else ""


def check_file(name: str, data: bytes) -> str:
    ext = _ext(name)
    if ext in BLOCKED_HINT or ext not in ALLOWED:
        raise LoadError("unsupported_type", ext=ext or "?")
    if len(data) == 0:
        raise LoadError("empty_file")
    if len(data) > MAX_BYTES:
        raise LoadError("file_too_big", mb=MAX_BYTES // (1024 * 1024))
    if ext in (".xlsx", ".xlsm") and data[:2] != b"PK":
        raise LoadError("bad_excel")
    if ext in (".csv", ".tsv", ".txt") and data[:2] == b"PK":
        raise LoadError("bad_csv")
    return ext


def detect_encoding(data: bytes) -> str:
    for enc in ("utf-8-sig", "utf-8", "cp1256", "utf-16", "latin-1"):
        try:
            data.decode(enc)
            return enc
        except (UnicodeDecodeError, UnicodeError):
            continue
    return "latin-1"


def excel_sheets(data: bytes) -> list[str]:
    from openpyxl import load_workbook
    try:
        wb = load_workbook(io.BytesIO(data), read_only=True, data_only=True)
    except Exception as exc:  # corrupt or password protected
        raise LoadError("bad_excel") from exc
    names = list(wb.sheetnames)
    wb.close()
    return names


def load_bytes(name: str, data: bytes, sheet: str | None = None) -> LoadedFile:
    ext = check_file(name, data)
    if ext in (".xlsx", ".xlsm"):
        sheets = excel_sheets(data)
        use = sheet if sheet in sheets else sheets[0]
        try:
            # data_only: cached values only, formulas are never evaluated or run
            df = pd.read_excel(io.BytesIO(data), sheet_name=use, engine="openpyxl", nrows=MAX_ROWS + 1)
        except Exception as exc:
            raise LoadError("bad_excel") from exc
        lf = LoadedFile(name, df, use, sheets)
    else:
        enc = detect_encoding(data)
        text = data.decode(enc, errors="replace")
        try:
            dialect = csv.Sniffer().sniff(text[:20000], delimiters=",;\t|")
            sep = dialect.delimiter
        except csv.Error:
            sep = "\t" if ext == ".tsv" else ","
        try:
            df = pd.read_csv(io.StringIO(text), sep=sep, nrows=MAX_ROWS + 1, dtype=str, keep_default_na=False)
        except Exception as exc:
            raise LoadError("bad_csv") from exc
        df = df.replace({"": pd.NA})
        lf = LoadedFile(name, df, None, None, enc)
    if len(lf.df) > MAX_ROWS:
        raise LoadError("too_many_rows", rows=MAX_ROWS)
    lf.df = lf.df.dropna(how="all").dropna(axis=1, how="all").reset_index(drop=True)
    lf.df.columns = [str(c).strip() for c in lf.df.columns]
    if lf.df.empty:
        raise LoadError("empty_file")
    return lf


def neutralize_formulas(df: pd.DataFrame) -> pd.DataFrame:
    """Prefix text cells that start with =, +, -, @ so spreadsheets never treat them as formulas on export."""
    out = df.copy()
    for c in out.columns:
        if out[c].dtype == object or str(out[c].dtype).startswith("string"):
            out[c] = out[c].map(lambda v: "'" + v if isinstance(v, str) and v[:1] in ("=", "+", "-", "@") else v)
    return out
