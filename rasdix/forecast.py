"""Simple, transparent forecasting: linear trend + weekday (or month) seasonality, with an uncertainty band.

We start with statistical models on purpose. They are explainable, fast, and honest about uncertainty.
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np
import pandas as pd


@dataclass
class ForecastResult:
    history: pd.DataFrame      # period, actual
    forecast: pd.DataFrame     # period, forecast, lower, upper
    freq: str
    mape: float | None         # backtest error on the held-out tail, percent
    method: str
    trend_pct: float           # slope as % of mean level per period
    warning: str | None = None


def _design(idx: pd.DatetimeIndex, t0: int, freq: str, k: int) -> np.ndarray:
    n = len(idx)
    t = np.arange(t0, t0 + n, dtype=float)
    cols = [np.ones(n), t]
    if freq == "D":
        dow = idx.day_of_week.values
        for d in range(1, 7):
            cols.append((dow == d).astype(float))
    elif freq == "W":
        pass
    elif freq == "MS" and k >= 24:
        mon = idx.month.values
        for m in range(2, 13):
            cols.append((mon == m).astype(float))
    return np.column_stack(cols)


def _fit_predict(y: pd.Series, horizon: int, freq: str):
    X = _design(y.index, 0, freq, len(y))
    # recent periods count more: a straight line over a long history misses level shifts and slow cycles
    n = len(y)
    half_life = {"D": 56, "W": 12, "MS": 9}.get(freq, 12)
    w = np.sqrt(0.5 ** ((n - 1 - np.arange(n)) / max(min(half_life, n / 2), 3)))
    beta, *_ = np.linalg.lstsq(X * w[:, None], y.values * w, rcond=None)
    fitted = X @ beta
    resid = y.values - fitted
    # the band comes from the recent misses, so it stays honest when the model drifts
    recent = resid[-max(min(n // 2, half_life * 2), X.shape[1] + 1):]
    dof = max(len(recent) - 1, 1)
    sigma = float(np.sqrt((recent ** 2).sum() / dof))
    step = {"D": pd.Timedelta(days=1), "W": pd.Timedelta(weeks=1)}.get(freq)
    fidx = (pd.date_range(y.index[-1] + step, periods=horizon, freq=freq) if step is not None
            else pd.date_range(y.index[-1] + pd.offsets.MonthBegin(1), periods=horizon, freq="MS"))
    Xf = _design(fidx, len(y), freq, len(y))
    pred = np.clip(Xf @ beta, 0, None)
    # the band widens with distance from the data
    widen = np.sqrt(1 + (np.arange(1, horizon + 1) / max(len(y), 1)))
    band = 1.96 * sigma * widen
    return fidx, pred, np.clip(pred - band, 0, None), pred + band, beta


def forecast_revenue(df: pd.DataFrame, horizon: int | None = None, freq: str | None = None) -> ForecastResult | None:
    live = df[~df["cancelled"]] if "cancelled" in df else df
    if "date" not in live or "revenue" not in live or live["date"].dropna().empty:
        return None
    span = (live["date"].max() - live["date"].min()).days
    if freq is None:
        freq = "D" if span < 90 else ("W" if span < 500 else "MS")
    s = live.set_index("date")["revenue"].resample(freq).sum()
    # drop the last bucket when it is partial
    if len(s) > 3:
        last_end = {"D": 0, "W": 6, "MS": 27}[freq]
        if (live["date"].max() - s.index[-1]).days < last_end:
            s = s.iloc[:-1]
    min_pts = {"D": 28, "W": 10, "MS": 8}[freq]
    if len(s) < min_pts:
        return ForecastResult(s.rename("actual").reset_index().rename(columns={"date": "period"}),
                              pd.DataFrame(columns=["period", "forecast", "lower", "upper"]), freq, None, "none", float("nan"),
                              "not_enough_history")
    horizon = horizon or {"D": 30, "W": 8, "MS": 3}[freq]
    fidx, pred, lo, hi, beta = _fit_predict(s, horizon, freq)
    # backtest: hold out the last 20 percent (at least one horizon of up to 8 periods)
    hold = max(min(horizon, len(s) // 5), 3)
    mape = None
    if len(s) - hold >= min_pts - 2:
        tr, te = s.iloc[:-hold], s.iloc[-hold:]
        _, p, *_ = _fit_predict(tr, hold, freq)
        denom = te.replace(0, np.nan).values
        err = np.abs(te.values - p) / denom
        mape = float(np.nanmean(err) * 100) if np.isfinite(err).any() else None
    mean_level = float(s.mean()) or 1.0
    trend = float(beta[1] / mean_level * 100)
    hist = s.rename("actual").reset_index().rename(columns={s.index.name or "date": "period"})
    fc = pd.DataFrame({"period": fidx, "forecast": pred, "lower": lo, "upper": hi})
    warning = None
    if mape is not None and mape > 40:
        warning = "low_accuracy"
    elif len(s) < min_pts * 1.5:
        warning = "short_history"
    return ForecastResult(hist, fc, freq, mape, "trend+seasonality", trend, warning)
