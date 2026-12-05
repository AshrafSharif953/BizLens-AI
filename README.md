# Rasdix | رصدكس

**Local-first business analytics for companies of any size. Your data never leaves your machine.**

Rasdix | رصدكس turns a messy sales export (CSV or Excel) into clear answers: what sells, what loses money, which customers matter, what looks wrong, and what next month may look like. No accounts, no cloud, no paid APIs. Everything runs on your own computer.

Arabic (Egyptian tone), English, French, Spanish and Turkish UI, dark and light themes, and one-click PDF/Excel/CSV reports.

A trial build can also run on a server (Streamlit Community Cloud or Hugging Face Spaces) for people who want to look before installing. That build says plainly that uploads go to the server, and it stores nothing. See [docs/DEPLOY.md](docs/DEPLOY.md). The Windows build stays offline.

---

## Features

- **Upload & mapping** — CSV/Excel upload with automatic column detection and a manual mapping fallback for unusual headers. Arabic Windows-1256 files, Arabic-Indic digits, decimal commas and day-first dates are read correctly; when a file's dates could be read two ways the app says so and lets you pick day/month or month/day.
- **Cleaning studio** — one-click automatic cleaning with a step-by-step report (spaces, duplicates, undated rows, rows with no revenue, stray negatives, name spellings), an outliers table with keep / cap / median / delete per column, duplicates, bad dates, negative and zero values, text-number coercion, formula-injection neutralization, a full log, and an undoable pipeline. The original file is never modified.
- **Overview dashboard** — revenue, orders, average basket, growth, top categories, and trend charts with date/store/category filters.
- **Sales analytics** — by period, weekday, category, and store; contribution and Pareto views.
- **Peak hours** — busiest hour, quietest hour and four dayparts from an order-time column, plus the single best weekday-and-hour slot.
- **Products** — margins, loss-makers, thin margins, price changes, fading sellers, and dead stock.
- **Customers** — segments (RFM-style), top customers, churn risk, and repeat-rate stats.
- **Insights** — automatic anomaly detection (outages, spikes, cancellations) with plain-language explanations and severity levels.
- **AI assistant** — a rules-based assistant that answers questions like "why did sales drop in June?" from your actual data. It never guesses: if the data can't answer, it says so. An optional bring-your-own LLM mode exists but is off by default, needs explicit consent, and sends aggregates only.
- **Forecasting** — simple, honest next-period forecasts with confidence bands and a clear warning when the data is too thin.
- **Reports** — one-click PDF, Excel, and CSV exports, safe against spreadsheet formula injection. The cleaned file downloads as Excel with a Changes sheet, or as CSV, and the page shows exactly what was changed and the data-health score before and after.
- **Decision layer** — the five things a manager should look at first, ranked by the money at stake rather than by rule order, each with the amount involved, the reason and the action, plus a one-page decisions PDF.
- **Decisions** — variance bridge (why revenue changed), what-if scenarios, decision tracker, debt tracker with reminder text, one-page executive brief PDF, data quality check, and a "why this score" breakdown.
- **Templates for other file types** — an expenses or invoices file gets its own overview (total amount, records, average, month-on-month change, biggest groups by category) instead of a sales dashboard; sales-only pages say so plainly when the file is another kind.
- **Customization** — 5 complete languages (ar, en, fr, es, tr: every UI string translated, Arabic right-to-left), dark/light, per-page filters, Cairo and Inter fonts.

## Privacy

- 100% local: no telemetry, no tracking, no external calls in the core app. The only network calls are the optional online sources (Google Sheet, SQL server, Shopify) and only when you connect one and press Read.
- Uploaded files stay in the session; nothing is sent anywhere.
- Optional LLM mode is opt-in, off by default, and sends aggregated numbers only — never raw rows.

## Install and run

```bash
git clone https://github.com/AshrafSharif953/Rasdix.git
cd Rasdix
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

**Windows, no command line:** install Python 3.10+ (tick "Add python.exe to PATH"), double-click `setup.bat` once, then `run.bat`. These scripts are written but have not been run on a real Windows machine yet.

Open http://localhost:8501, upload `data/sample_store.csv` (included) or your own file, and explore.

### Demo data

`data/` includes a sample store export with planted problems so you can see every feature fire: a product sold at a loss, thin-margin items, a fading seller, a price jump, a five-day sales outage, a demand spike, and a cancellation wave. `data/sample_messy.csv` exercises the cleaning studio.

## Tests

```bash
pip install -r requirements-dev.txt
python -m pytest -q
```

The test suite (run `python -m pytest -q`, about 170 tests) covers schema detection, cleaning, metrics, anomalies, forecasting, assistant guardrails, report generation, i18n completeness, and formula-injection safety. A page smoke test (`python scripts/apptest_all_pages.py ar en`) opens all 15 pages in both languages and fails on any exception. CI runs both on Windows with the newest pandas before it builds anything, and fails the build if one test fails.

## Project structure

```
app.py                  Streamlit app (12 pages)
rasdix/                Core library (pure Python, no UI)
  schema.py             Column detection & mapping
  loader.py             CSV/Excel loading
  cleaning.py           Cleaning pipeline + audit log
  metrics.py            KPIs and aggregations
  products.py           Product analytics
  customers.py          Customer segmentation
  anomaly.py            Anomaly detection
  forecast.py           Forecasting
  assistant.py          Rules-based assistant
  insights.py           Insight engine
  reports.py            PDF/Excel/CSV export
  i18n.py               UI strings (ar, en; fr, es, tr in locales/)
  theme.py, charts.py   Styling and Plotly helpers
  llm.py                Optional BYO-LLM adapter (off by default)
scripts/                Sample-data generator and page smoke tests
tests/                  Pytest suite
data/                   Sample datasets
```

## Data sources

File, folder and local SQLite work offline. Three online sources are optional (Sources page):

- **Google Sheet**: a sheet published to the web or shared as "anyone with the link can view". Paste the link.
- **SQL database**: put the address in an environment variable named `RASDIX_DB_<name>` (never stored by Rasdix) and give a SELECT query. For PostgreSQL or MySQL install the driver from `requirements-extra.txt`. Tested on SQLite only.
- **Shopify**: shop address plus the name of an environment variable `RASDIX_SHOPIFY_<name>` holding an Admin API token with read access to orders. Tested on recorded sample data, not a live shop. An exported orders CSV also works as a normal file.

Nothing is written back to any source and no password or token is saved.

## Limits (honest ones)

- Forecasts are statistical baselines, not magic; short histories get wide bands.
- The assistant is rules-based: it is truthful and data-grounded, but it answers known question types, not free-form chat.
- Very large files (hundreds of thousands of rows) work but may feel slow in some charts; DuckDB is used where it helps.

## License

**PolyForm Internal Use License 1.0.0.** Free to use inside any company, including commercial internal use, and free to change for that purpose. You may not redistribute the software, sell it, or rename it and pass it off as your own. The full terms are in [LICENSE](LICENSE).

Copyright (c) 2026 Ashraf Sharif.

---

# رصدكس | Rasdix

**تحليلات أعمال محلية ١٠٠٪ للشركات من أي حجم. بياناتك لا تغادر جهازك أبداً.**

رصدكس يحوّل ملف مبيعات (CSV أو Excel) إلى إجابات واضحة: ماذا يُباع، ماذا يخسر، من هم عملاؤك المهمون، ما الذي يبدو غريباً، وكيف قد يبدو الشهر القادم. بدون حسابات، بدون سحابة، بدون اشتراكات مدفوعة.

## التشغيل

```bash
pip install -r requirements.txt
streamlit run app.py
```

افتح http://localhost:8501 وارفع ملف `data/sample_store.csv` المرفق أو ملفك الخاص.

## الخصوصية

- كل شيء يعمل محلياً على جهازك: لا تتبع ولا إرسال لأي بيانات.
- المساعد الذكي قائم على قواعد ويحلل بياناتك الفعلية، ولا يخمّن أبداً: إذا لم تكن البيانات كافية للإجابة يقول لك ذلك بوضوح.
- وضع الـ LLM الاختياري مغلق افتراضياً، يحتاج موافقتك الصريحة، ويرسل أرقاماً مجمعة فقط.

## المزايا

رفع وتنظيف الملفات، لوحة مؤشرات، تحليل مبيعات ومنتجات وعملاء، كشف المشاكل تلقائياً (انقطاع مبيعات، قفزات، إلغاءات)، توقعات بسيطة وصادقة، تقارير PDF وExcel وCSV بضغطة واحدة، خمس لغات (عربي وإنجليزي وفرنسي وإسباني وتركي)، ووضع ليلي ونهاري.

## الرخصة

**رخصة PolyForm للاستخدام الداخلي 1.0.0.** مجاني للاستخدام جوه أي شركة، بما فيه الاستخدام التجاري الداخلي، ومجاني تعدّله لنفس الغرض. ممنوع توزيع البرنامج أو بيعه أو تغيير اسمه ونسبه لنفسك. الشروط الكاملة في ملف [LICENSE](LICENSE).

حقوق النشر محفوظة لأشرف شريف، 2026.
