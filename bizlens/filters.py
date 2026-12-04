"""Date, product, city and payment filters, plus period comparison."""
from __future__ import annotations

from dataclasses import dataclass, field

import pandas as pd


@dataclass
class Filters:
    start: pd.Timestamp | None = None
    end: pd.Timestamp | None = None
    products: list[str] = field(default_factory=list)
    cities: list[str] = field(default_factory=list)
    payments: list[str] = field(default_factory=list)
    categories: list[str] = field(default_factory=list)
    include_cancelled: bool = True


def apply_filters(frame: pd.DataFrame, f: Filters) -> pd.DataFrame:
    df = frame
    if "date" in df:
        if f.start is not None:
            df = df[df["date"] >= pd.Timestamp(f.start)]
        if f.end is not None:
            df = df[df["date"] < pd.Timestamp(f.end) + pd.Timedelta(days=1)]
    for col, vals in (("product", f.products), ("city", f.cities), ("payment", f.payments), ("category", f.categories)):
        if vals and col in df:
            df = df[df[col].isin(vals)]
    if not f.include_cancelled and "cancelled" in df:
        df = df[~df["cancelled"]]
    return df


def previous_period(frame_all: pd.DataFrame, f: Filters) -> tuple[pd.Timestamp, pd.Timestamp] | None:
    """The equal-length window immediately before the selected one."""
    if "date" not in frame_all or f.start is None or f.end is None:
        return None
    start, end = pd.Timestamp(f.start), pd.Timestamp(f.end)
    days = (end - start).days + 1
    pend = start - pd.Timedelta(days=1)
    pstart = pend - pd.Timedelta(days=days - 1)
    return pstart, pend
