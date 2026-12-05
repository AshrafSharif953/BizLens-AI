"""Generate the demo datasets (synthetic, deterministic). Run: python scripts/make_sample_data.py"""
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
rng = np.random.default_rng(42)

CATS = {
    "Electronics": ["Wireless Earbuds", "Phone Charger 30W", "Power Bank 10000", "Smart Watch", "Bluetooth Speaker", "USB Cable Pack", "Webcam HD"],
    "Home": ["Coffee Mug Set", "LED Desk Lamp", "Storage Box", "Wall Clock", "Bed Sheet Set", "Kitchen Scale", "Scented Candle"],
    "Fashion": ["Cotton T-Shirt", "Denim Jacket", "Running Shoes", "Leather Wallet", "Sunglasses", "Backpack", "Wool Scarf"],
    "Beauty": ["Face Cream", "Hair Oil", "Perfume 50ml", "Lip Balm Set", "Sunscreen SPF50", "Hand Soap Pack"],
    "Sports": ["Yoga Mat", "Water Bottle", "Resistance Bands"],
}
CITIES = {"Cairo": .34, "Alexandria": .18, "Giza": .14, "Mansoura": .08, "Tanta": .06, "Aswan": .04, "Luxor": .05, "Port Said": .05, "Suez": .06}
PAY = {"Cash on delivery": .50, "Credit card": .28, "Vodafone Cash": .14, "Fawry": .08}


def build() -> pd.DataFrame:
    products = []
    for cat, names in CATS.items():
        for n in names:
            cost = float(rng.uniform(40, 700))
            margin = float(rng.uniform(0.18, 0.55))
            products.append((n, cat, round(cost, 2), round(cost / (1 - margin), 2)))
    products = pd.DataFrame(products, columns=["product", "category", "cost", "price"])
    # three problem products on purpose: one sold at a loss, two with thin margin
    products.loc[products["product"] == "Smart Watch", "price"] = products.loc[products["product"] == "Smart Watch", "cost"] * 0.93
    products.loc[products["product"] == "Webcam HD", "price"] = products.loc[products["product"] == "Webcam HD", "cost"] * 1.04
    products.loc[products["product"] == "Wall Clock", "price"] = products.loc[products["product"] == "Wall Clock", "cost"] * 1.06
    pop = rng.dirichlet(np.ones(len(products)) * 0.8)
    days = pd.date_range("2025-01-01", "2025-12-31")
    customers = [f"C{1000 + i}" for i in range(900)]
    cweights = rng.pareto(2.2, len(customers)) + 1
    cweights /= cweights.sum()
    rows = []
    oid = 50000
    for d in days:
        season = 1 + 0.25 * np.sin((d.dayofyear - 60) / 365 * 2 * np.pi) + (0.35 if d.month in (11, 12) else 0)
        dow = [1.1, 1.0, 0.95, 0.95, 1.2, 1.3, 1.15][d.dayofweek]
        trend = 1 + 0.0009 * d.dayofyear
        lam = 9 * season * dow * trend
        if d.month == 6 and 10 <= d.day <= 14:
            lam *= 0.35                        # a site outage: sales drop
        if d == pd.Timestamp("2025-11-28"):
            lam *= 3.2                         # Black Friday spike
        n_orders = rng.poisson(lam)
        for _ in range(n_orders):
            oid += 1
            cust = rng.choice(customers, p=cweights)
            city = rng.choice(list(CITIES), p=np.array(list(CITIES.values())) / sum(CITIES.values()))
            pay = rng.choice(list(PAY), p=np.array(list(PAY.values())) / sum(PAY.values()))
            k = rng.choice([1, 1, 1, 2, 2, 3], p=[.3, .2, .2, .15, .1, .05])
            canc_p = 0.06 + (0.18 if (d.month == 9 and city == "Suez") else 0)
            status = rng.choice(["Cancelled", "Completed"], p=[canc_p, 1 - canc_p])
            for pi in rng.choice(len(products), size=k, p=pop, replace=False):
                p = products.iloc[pi]
                q = int(rng.choice([1, 1, 1, 2, 3]))
                price = p["price"] * (1 + rng.normal(0, 0.02))
                if p["product"] == "Wireless Earbuds" and d.month >= 8:
                    price *= 1.4                # a price jump
                if p["product"] == "Running Shoes" and d.month >= 9:
                    q = 1 if rng.random() < 0.6 else 0
                    if q == 0:
                        continue                # a product that fades
                rows.append((oid, d.date().isoformat(), p["product"], p["category"], q, round(price, 2),
                             round(price * q, 2), round(p["cost"] * q, 2), cust, city, pay, status))
    df = pd.DataFrame(rows, columns=["order_id", "date", "product", "category", "quantity", "unit_price", "revenue", "cost",
                                     "customer_id", "city", "payment_method", "status"])
    # order times: quiet at dawn, a lunch bump and a clear evening peak, like a real store
    trng = np.random.default_rng(7)
    hour_w = np.array([0.4, 0.25, 0.15, 0.12, 0.12, 0.2, 0.5, 1.2, 2.2, 3.2, 4.2, 5.2,
                       6.2, 7.8, 7.2, 6.2, 5.6, 6.2, 7.8, 9.8, 10.4, 8.6, 4.6, 1.6])
    hrs = trng.choice(24, size=len(df), p=hour_w / hour_w.sum())
    mins = trng.integers(0, 60, len(df))
    df.insert(2, "order_time", [f"{h:02d}:{m:02d}" for h, m in zip(hrs, mins)])
    return df


def expenses() -> pd.DataFrame:
    """A vendor expenses file: invoices and payments, not sales."""
    erng = np.random.default_rng(11)
    vendors = ["Cairo Paper Co", "Delta Packaging", "Nile Logistics", "Smart Ads", "Fresh Foods", "Tech Supplies",
               "City Rent", "Power Utility", "Clean Pro", "Print House"]
    cats = ["Packaging", "Marketing", "Logistics", "Rent", "Utilities", "Salaries", "IT", "Maintenance"]
    days = pd.date_range("2025-01-01", "2025-12-31")
    rows, inv = [], 90000
    for _ in range(520):
        d = days[erng.integers(0, len(days))]
        inv += 1
        v = vendors[erng.integers(0, len(vendors))]
        c = cats[erng.integers(0, len(cats))]
        amount = float(round(erng.gamma(2.0, 900.0) + 250, 2))
        status = "Paid" if erng.random() < 0.72 else ("Due" if erng.random() < 0.6 else "Overdue")
        rows.append((f"INV-{inv}", d.date().isoformat(), v, c, amount, status))
    return (pd.DataFrame(rows, columns=["invoice_no", "date", "vendor", "category", "amount", "status"])
            .sort_values("date").reset_index(drop=True))


def messy(df: pd.DataFrame) -> pd.DataFrame:
    """A small, dirty copy for the cleaning demo."""
    m = df.sample(600, random_state=1).copy().reset_index(drop=True)
    m = pd.concat([m, m.sample(25, random_state=2)], ignore_index=True)          # duplicates
    m.loc[m.sample(30, random_state=3).index, "city"] = np.nan                  # missing
    m.loc[m.sample(40, random_state=4).index, "city"] = "  cairo "              # spelling variants
    m.loc[m.sample(25, random_state=5).index, "category"] = "electronics"
    m.loc[m.sample(8, random_state=6).index, "unit_price"] = -m["unit_price"].abs()
    m.loc[m.sample(10, random_state=7).index, "date"] = "not a date"
    return m


if __name__ == "__main__":
    d = build()
    (ROOT / "data").mkdir(exist_ok=True)
    d.to_csv(ROOT / "data" / "sample_store.csv", index=False)
    messy(d).to_csv(ROOT / "data" / "sample_messy.csv", index=False)
    expenses().to_csv(ROOT / "data" / "sample_expenses.csv", index=False)
    ar = d.rename(columns={"order_id": "رقم الطلب", "date": "التاريخ", "order_time": "وقت الطلب", "product": "المنتج", "category": "الفئة", "quantity": "الكمية",
                           "unit_price": "السعر", "revenue": "الإجمالي", "cost": "التكلفة", "customer_id": "العميل",
                           "city": "المدينة", "payment_method": "طريقة الدفع", "status": "الحالة"})
    ar["الحالة"] = ar["الحالة"].map({"Cancelled": "ملغي", "Completed": "مكتمل"})
    ar.head(3000).to_excel(ROOT / "data" / "sample_store_ar.xlsx", index=False)
    print(len(d), "rows", d["date"].min(), d["date"].max())
