"""The few things a manager should look at first, ranked by the money at stake.

Every item carries a real amount computed from the file, so the ranking is by exposure, not by rule order.
"""
from __future__ import annotations

import pandas as pd

from . import customers as cust
from . import products as prod
from . import templates as tpl


def rank(df: pd.DataFrame, raw: pd.DataFrame | None = None, max_items: int = 5) -> list[dict]:
    """[{key, level, amount, params}] sorted by amount, biggest exposure first."""
    if df is None or df.empty:
        return []
    live = df[~df["cancelled"]] if "cancelled" in df else df
    items: list[dict] = []

    # 1. products sold at a loss
    if "product" in live and "profit" in live:
        t = prod.product_table(df)
        if not t.empty and "profit" in t:
            loss = prod.losing_money(t)
            if not loss.empty:
                total = float(loss["profit"].abs().sum())
                top = loss.iloc[0]
                items.append({"key": "dec_losing", "level": "risk", "amount": total,
                              "params": {"n": len(loss), "name": str(top["product"]), "loss": abs(float(top["profit"]))}})

    # 2. cancelled orders: money that was booked and then lost
    if "cancelled" in df and bool(df["cancelled"].any()):
        rev = float(df[df["cancelled"]]["revenue"].sum())
        if rev > 0:
            items.append({"key": "dec_cancel", "level": "risk", "amount": rev, "params": {"amount": rev}})

    # 3. products whose sales are falling
    dec = prod.declining(df)
    if not dec.empty:
        lost = float((dec["before"] - dec["recent"]).clip(lower=0).sum())
        if lost > 0:
            r = dec.iloc[0]
            items.append({"key": "dec_declining", "level": "warn", "amount": lost,
                          "params": {"n": len(dec), "name": str(r["product"]), "drop": abs(float(r["change_pct"])), "lost": lost}})

    # 4. customers who used to buy and stopped
    ct = cust.customer_table(df)
    if not ct.empty and len(ct) >= 20:
        rf = cust.rfm(df)
        if not rf.empty and "segment" in rf:
            ar = rf[rf["segment"] == "at_risk"]
            if len(ar) >= 5:
                v = float(ar["monetary"].sum())
                items.append({"key": "dec_at_risk", "level": "warn", "amount": v, "params": {"n": len(ar), "value": v}})

    # 5. the month-on-month change, for any kind of file
    m = tpl.monthly(df)
    if len(m) >= 2:
        last, prev = float(m["revenue"].iloc[-1]), float(m["revenue"].iloc[-2])
        delta = last - prev
        if prev and abs(delta) / abs(prev) >= 0.10:
            items.append({"key": "dec_change", "level": "warn" if delta < 0 else "good", "amount": abs(delta),
                          "params": {"delta": delta, "pct": delta / abs(prev) * 100}})

    # 6. one group carrying too much of the total, for any kind of file
    s = tpl.summary(df, raw)
    if s["group_field"] and not s["top"].empty:
        top = s["top"].iloc[0]
        share = float(top["share"]) * 100
        if share >= 10 or not items:
            items.append({"key": "dec_top_group", "level": "info", "amount": float(top["amount"]),
                          "params": {"name": str(top["group"]), "amount": float(top["amount"]), "share": share,
                                     "field": s["group_field"]}})

    items.sort(key=lambda x: x["amount"], reverse=True)
    # colour follows the money: the share of total revenue at stake decides red / orange / blue,
    # so a bigger amount is never shown milder than a smaller one
    total = float(live["revenue"].sum()) if "revenue" in live else 0.0
    if total > 0:
        for it in items:
            if it["level"] == "good":
                continue
            share = it["amount"] / total
            it["level"] = "risk" if share >= 0.05 else ("warn" if share >= 0.01 else "info")
    return items[:max_items]
