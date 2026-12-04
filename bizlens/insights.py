"""Evidence-based recommendations. Every item cites the numbers that triggered it."""
from __future__ import annotations

import numpy as np
import pandas as pd

from . import anomaly as anom
from . import customers as cust
from . import forecast as fc
from . import metrics as mt
from . import products as prod


def recommendations(df: pd.DataFrame, max_items: int = 10) -> list[dict]:
    """Each: {level: risk|warn|good|info, key, params}. Keys are translated in the UI."""
    out: list[dict] = []
    k = mt.kpis(df)
    t = prod.product_table(df)
    if not t.empty and "profit" in t:
        loss = prod.losing_money(t)
        if not loss.empty:
            r = loss.iloc[0]
            out.append({"level": "risk", "key": "rec_losing", "params": {"n": len(loss), "name": str(r["product"]), "loss": abs(float(r["profit"]))}})
        thin = prod.low_margin(t)
        thin = thin[thin["profit"] >= 0] if not thin.empty else thin
        if not thin.empty:
            r = thin.iloc[0]
            out.append({"level": "warn", "key": "rec_thin", "params": {"n": len(thin), "name": str(r["product"]), "margin": float(r["margin_pct"])}})
        abc = prod.abc_classes(t)
        if not abc.empty:
            a_n = int((abc["abc"] == "A").sum())
            out.append({"level": "info", "key": "rec_focus", "params": {"a": a_n, "total": len(abc), "top": str(abc.iloc[0]["product"])}})
    dec = prod.declining(df)
    if not dec.empty:
        r = dec.iloc[0]
        out.append({"level": "warn", "key": "rec_declining", "params": {"n": len(dec), "name": str(r["product"]), "drop": abs(float(r["change_pct"]))}})
    cr = k["cancel_rate"]
    if not np.isnan(cr) and cr >= 10:
        out.append({"level": "risk", "key": "rec_cancel", "params": {"rate": float(cr)}})
    for dim in ("payment", "city"):
        cb = mt.cancellation_by(df, dim)
        if not cb.empty and not np.isnan(cr):
            worst = cb[cb["count"] >= 30].head(1)
            if not worst.empty and worst.iloc[0]["rate"] >= max(2 * cr, 12):
                out.append({"level": "warn", "key": "rec_cancel_dim", "params": {"dim": dim, "name": str(worst.iloc[0][dim]), "rate": float(worst.iloc[0]["rate"]), "avg": float(cr)}})
    ct = cust.customer_table(df)
    if not ct.empty and len(ct) >= 20:
        rs = cust.repeat_summary(ct)
        if rs["top10_share"] >= 30:
            out.append({"level": "warn", "key": "rec_concentration", "params": {"share": rs["top10_share"]}})
        if rs["repeat_rate"] < 20:
            out.append({"level": "warn", "key": "rec_repeat_low", "params": {"rate": rs["repeat_rate"]}})
        rf = cust.rfm(df)
        if not rf.empty:
            ar = rf[rf["segment"] == "at_risk"]
            if len(ar) >= 5:
                out.append({"level": "warn", "key": "rec_at_risk", "params": {"n": len(ar), "value": float(ar["monetary"].sum())}})
    seg = anom.segment_changes(df, "city")
    if seg:
        a = seg[0]
        out.append({"level": "warn", "key": "rec_city_drop", "params": {"name": a.subject.split(":", 1)[1], "drop": abs(a.score)}})
    res = fc.forecast_revenue(df)
    if res is not None and not res.forecast.empty and not np.isnan(res.trend_pct):
        out.append({"level": "good" if res.trend_pct > 0.2 else ("warn" if res.trend_pct < -0.2 else "info"),
                    "key": "rec_trend", "params": {"pct": float(res.trend_pct), "freq": res.freq}})
    if not out:
        out.append({"level": "good", "key": "rec_none", "params": {}})
    order = {"risk": 0, "warn": 1, "info": 2, "good": 3}
    return sorted(out, key=lambda x: order[x["level"]])[:max_items]
