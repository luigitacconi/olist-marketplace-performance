# Olist Marketplace Performance

**Independent portfolio project** analyzing sales concentration, delivery reliability, and customer review scores on the [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) (`Jan 2017 – Aug 2018`, **96,211** delivered orders, **BRL 13.18M** merchandise value).

**Stack:** Python (`pandas`, `matplotlib`), SQL (`DuckDB`), Excel (independent formula reconciliation), plus an optional text-classification extension using a decision model (`typesafe/jev-1.13` via OpenRouter).

---

## Key Findings (Jan 2017 – Aug 2018)

1. **Sales grew rapidly in 2017, stabilized in 2018, and concentrate heavily in top categories and states:** Delivered orders rose from `750` in Jan 2017 (`BRL 112k`) to a peak of `7,289` in Nov 2017 (`BRL 988k`, `+62.8%` orders MoM), dropped `-24.4%` in Dec 2017, and plateaued in 2018 (`6,099–7,069` orders/month; `BRL 826k–978k/month`). Out of `74` categories, the top `10` generate **`62.5%`** of merchandise value (top `8` = `54.5%`, top `18` = `81.3%`). Geographically, **São Paulo (`SP`)** alone accounts for **`38.4%`** of merchandise value and **`42.0%`** of orders (`40,406`); the top 3 states (`SP`, `RJ`, `MG`) generate **`63.4%`**.
2. **Delivery delays average `6.8%` overall, but spike in peak periods and diverge sharply across major states:** Across `96,203` evaluable deliveries (median `10` days, 90th percentile `23` days), `6,531` arrived after the promised calendar date (`6.79%`; median delay `7` days, p90 `22` days). Late rates spiked to **`12.4%`** in Nov 2017, **`14.1%`** in Feb 2018, and **`19.0%`** in Mar 2018 (`1,328` late), before dropping to **`1.2%`** in Jun 2018. Among the `12` states with `≥1,000` deliveries, late rates range from `4.1%` (`PR`) and `4.5%` (`SP`) up to **`12.1%`** in `RJ` (`n=12,310`, `1,495` late deliveries), **`12.2%`** in `BA`, and **`13.8%`** in `CE`.
3. **Late orders receive far more 1–2 star reviews (`62.4%` vs. `9.2%`), driven mainly by surveys answered before delivery:** Across `95,560` matched deliveries (`99.3%` review coverage), low review scores occur on **`62.4%`** of late orders (`n=6,378`) vs. **`9.2%`** of on-time orders (`n=89,182`), holding consistently across all `14` states with `≥100` reviews per group (`8.6%–11.3%` on-time vs. `52.1%–73.1%` late). Separating by answer timing shows **`80.7%`** low scores when late orders are reviewed *before* delivery (`n=4,471`) vs. **`19.5%`** when reviewed *at or after* delivery (`n=1,907`). Classifying the `2,745` Portuguese comments written on these late low-score orders further shows that **`87.1%`** of pre-delivery complaints (`n=2,496`) cite delivery alone, whereas post-delivery complaints (`n=249`) shift sharply toward product issues (**`39.0%`** product alone, **`12.0%`** both) — see the [Review Text Classification Extension](#review-text-classification-extension-jev_analysis) below.

Read the plain-language summary for non-technical readers in **[`docs/executive_summary.md`](docs/executive_summary.md)**.

---

## Documentation

| Document | Contents |
|---|---|
| [`docs/executive_summary.md`](docs/executive_summary.md) | Plain-language summary for non-technical readers answering the three business questions |
| [`docs/methodology.md`](docs/methodology.md) | Business brief, population definitions, data dictionary, and USD view conventions |
| [`docs/data_quality.md`](docs/data_quality.md) | Quantified keys, missing values, anomalies, exclusions, and main-period selection |
| [`docs/data_source_and_license.md`](docs/data_source_and_license.md) | Kaggle source, version, CC BY-NC-SA 4.0 terms, and redistribution rules |

---

## Visual Highlights

### 1. Sales — How did sales perform?

![Monthly delivered merchandise value in BRL thousands from Jan 2017 to Aug 2018 showing 2017 growth, Nov 2017 peak at 988k BRL, and 2018 plateau](charts/images/01_monthly_sales.png)

![Top 10 product categories by delivered merchandise value generating 62.5 percent of total BRL 13.18M value](charts/images/02_top_categories.png)

![Top 10 destination states by delivered merchandise value led by Sao Paulo at 38.4 percent of value and 42.0 percent of orders](charts/images/03_sales_by_state.png)

### 2. Service — Where and when do delivery delays happen?

![Monthly late delivery rate from Jan 2017 to Aug 2018 with spikes in Nov 2017 at 12.4 percent and Mar 2018 at 19.0 percent](charts/images/04_late_deliveries_by_month.png)

![Late delivery rate across the 12 destination states with at least 1,000 deliveries ranging from 13.8 percent in CE to 4.1 percent in PR](charts/images/05_late_deliveries_by_state.png)

### 3. Experience — How do late deliveries relate to customer reviews?

![Low review score rate comparing on-time and late deliveries overall and split by whether the review was answered before or after delivery](charts/images/06_punctuality_vs_reviews.png)

---

## Review Text Classification Extension (`Jev_Analysis`)

### Follow-up question

The quantitative experience analysis shows that late orders receive 1–2 star scores `80.7%` of the time when answered *before* delivery (`n=4,471`) vs. `19.5%` when answered *at or after* delivery (`n=1,907`). To understand **what customers actually complain about**, this optional extension classifies all **`2,745`** non-empty Portuguese review comments left on late, 1–2 star orders (out of `3,981` total late low-score orders in the main period).

### Why a decision model (not a generative chatbot)

Classification is performed with **`typesafe/jev-1.13`** via OpenRouter's Decisions API. Unlike a generative chatbot that outputs free-form text, a **decision model** evaluates each review against a fixed, auditable JSON schema ([`Jev_Analysis/jev_analysis.json`](Jev_Analysis/jev_analysis.json)) containing:
- **4 mutually exclusive categories** (`delivery`, `product`, `both`, `other_unclear`) with explicit inclusion criteria;
- **8 real Olist Portuguese examples** (2 per category) anchoring boundary cases.

For every review, the model returns **one constrained label** and a **confidence score** — making bulk text classification schema-safe and low-cost (**`2,745 / 2,745`** classified, **`0`** errors, mean confidence **`0.944`**, total API cost **`$0.12873`**).

![Horizontal 100 percent stacked bar chart showing complaint reasons across 2,745 late 1-2 star reviews overall and split before vs at or after delivery](Jev_Analysis/chart/jev_complaint_reasons.png)

| Group | Delivery issue | Product issue | Both (delivery + product) | Other / unclear |
|---|---:|---:|---:|---:|
| **All late reviews (`n=2,745`)** | **83.3%** (`2,287`, conf `0.955`) | **4.6%** (`126`, conf `0.896`) | **1.5%** (`41`, conf `0.828`) | **10.6%** (`291`, conf `0.896`) |
| **Before delivery (`n=2,496`)** | **87.1%** (`2,175`) | **1.2%** (`29`) | **0.4%** (`11`) | **11.3%** (`281`) |
| **At or after delivery (`n=249`)** | **45.0%** (`112`) | **39.0%** (`97`) | **12.0%** (`30`) | **4.0%** (`10`) |

- **Takeaway:** Pre-delivery low-score comments are overwhelmingly about the delay or non-delivery itself (`87.1%`). Once the package arrives, complaints shift sharply: product issues (`39.0%`) and combined delivery + product issues (`12.0%`) together represent more than half of post-delivery complaints, while pure delivery complaints fall to `45.0%`.

---

## Workflow and Traceability

```text
data/raw/*.csv  ─▶  Pandas_Analysis/ (quality checks & 3 analyses)  ─▶  charts/generate_charts.py (6 PNGs)
                │                                                   └─▶  Jev_Analysis/ (decision-model text classification + chart)
                ├─▶  sql_Analysis/ (DuckDB analytical tables & 10 queries)
                └─▶  Excel_Analysis/check_Olist.xlsx (independent SUMIFS / COUNTIFS check)
```

Every chart and finding traces directly back to the analysis scripts and SQL queries:

| Business question | Python script | SQL query (`sql_Analysis/analysis.sql`) | Visual |
|---|---|---|---|
| **Sales — monthly trend** | [`sales_analysis.py`](Pandas_Analysis/sales_analysis.py) (`sales_by_month`) | Queries 1 & 6 | [`01_monthly_sales.png`](charts/images/01_monthly_sales.png) |
| **Sales — categories** | [`sales_analysis.py`](Pandas_Analysis/sales_analysis.py) (`sales_by_category`) | Queries 2 & 7 | [`02_top_categories.png`](charts/images/02_top_categories.png) |
| **Sales — destination states** | [`sales_analysis.py`](Pandas_Analysis/sales_analysis.py) (`orders_by_state`) | Query 3 | [`03_sales_by_state.png`](charts/images/03_sales_by_state.png) |
| **Service — monthly delays** | [`service_analysis.py`](Pandas_Analysis/service_analysis.py) (`deliveries_by_month`) | Queries 4, 8, 9 & 10 | [`04_late_deliveries_by_month.png`](charts/images/04_late_deliveries_by_month.png) |
| **Service — state reliability** | [`service_analysis.py`](Pandas_Analysis/service_analysis.py) (`deliveries_by_state`) | Pandas only | [`05_late_deliveries_by_state.png`](charts/images/05_late_deliveries_by_state.png) |
| **Experience — punctuality & timing** | [`experience_analysis.py`](Pandas_Analysis/experience_analysis.py) (`summarize_punctuality_scores`, `punctuality_scores_by_state`) | Query 5 | [`06_punctuality_vs_reviews.png`](charts/images/06_punctuality_vs_reviews.png) |
| **Experience — complaint reasons *(extension)*** | [`jev_analysis.py`](Jev_Analysis/jev_analysis.py), [`analyze_results.py`](Jev_Analysis/analyze_results.py) | Extension (text classification) | [`jev_complaint_reasons.png`](Jev_Analysis/chart/jev_complaint_reasons.png) |

---

## Repository Structure

```text
Pandas_Analysis/     Data quality verification scripts and the three business analyses (sales, service, experience)
sql_Analysis/        DuckDB runner, analytical tables (DECIMAL(18,2)), and 10 analysis queries
Excel_Analysis/      Independent Excel reconciliation workbook (embedded copy and formulas)
charts/              Matplotlib chart generator reusing Pandas_Analysis/ functions + exported PNGs (charts/images/)
Jev_Analysis/        Optional review-text classification extension (decision-model schema, runner, saved CSV, offline summary, and chart)
data/                Download instructions (raw CSVs and local DuckDB stay out of Git)
docs/                Executive summary, methodology, data quality report, and license details
```

---

## How to Reproduce

### 1. Setup and raw data

Download the Olist CSV files from [Kaggle](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) into `data/raw/` following [`data/README.txt`](data/README.txt), then create the virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 2. Data quality checks

Reproduces every count in [`docs/data_quality.md`](docs/data_quality.md):

```powershell
python Pandas_Analysis/run_checks.py
```

| Script | Reproduces |
|---|---|
| `checks_structure_keys.py` | Section 1 — structure, uniqueness, and referential integrity |
| `checks_dates_amounts.py` | Section 2 — types, date conversion, decimal precision, and totals |
| `checks_missing_values.py` | Section 3 — missing values across orders, products, and reviews |
| `checks_anomalies.py` | Section 4 — quantified anomalies and exclusions |
| `checks_temporal_coverage.py` | Section 5 — monthly coverage and main-period selection |

### 3. Python analyses and charts

Run each analysis from the repository root:

```powershell
python Pandas_Analysis/sales_analysis.py
python Pandas_Analysis/service_analysis.py
python Pandas_Analysis/experience_analysis.py
```

Regenerate all six PNG charts in `charts/images/`:

```powershell
python charts/generate_charts.py
```

### 4. SQL stage (DuckDB)

Imports the raw CSVs, builds `clean_orders` (one row per order) and `clean_items` (one row per item) with `DECIMAL(18,2)` monetary precision, runs all verification checks and 10 analysis queries, and exports local `data/olist.duckdb`, `data/clean_orders.csv`, and `data/clean_items.csv`:

```powershell
python sql_Analysis/run_sql.py
```

- [`sql_Analysis/create_tables.sql`](sql_Analysis/create_tables.sql) — pre-aggregates items, payments, and deduplicated reviews before joining onto `orders`, preventing row multiplication.
- [`sql_Analysis/analysis.sql`](sql_Analysis/analysis.sql) — 9 analysis blocks / 10 queries covering monthly trends, MoM changes (`LAG`), category concentration (window functions), delivery delays, and review timing.

### 5. Excel reconciliation

[`Excel_Analysis/check_Olist.xlsx`](Excel_Analysis/check_Olist.xlsx) embeds copies of the orders and items tables and recomputes the core metrics with `COUNTIFS` and `SUMIFS` (zero difference against Python and SQL):

| Check | Reconciled value |
|---|---:|
| Total orders (full dataset) | 99,441 |
| Total items (full dataset) | 112,650 |
| Delivered orders in main period (`2017-01` → `2018-08`) | 96,211 |
| Delivered merchandise value in main period | 13,181,027.13 BRL |
| Delivered orders placed in Nov 2017 | 7,289 |
| Delivered merchandise value in Nov 2017 | 987,765.37 BRL |

### 6. Review text classification extension (`Jev_Analysis`)

Reproduce all summary tables and regenerate the chart **offline** (no API key or raw CSVs required) from the saved classification results in [`Jev_Analysis/jev_results.csv`](Jev_Analysis/jev_results.csv):

```powershell
python Jev_Analysis/analyze_results.py
python Jev_Analysis/chart/generate_jev_chart.py
```

To re-run live classification from scratch on `data/raw/`, paste an OpenRouter API key into `API_KEY` in [`Jev_Analysis/jev_analysis.py`](Jev_Analysis/jev_analysis.py) and run:

```powershell
python Jev_Analysis/jev_analysis.py
```

*(Reference run: `2,745 / 2,745` valid classifications, `0` errors, total API cost `$0.12873`.)*

---

## Data Source and License

[Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) is licensed under **CC BY-NC-SA 4.0**. Raw CSV files are not committed to this repository; derivative data artifacts ([`Excel_Analysis/check_Olist.xlsx`](Excel_Analysis/check_Olist.xlsx) and [`Jev_Analysis/jev_results.csv`](Jev_Analysis/jev_results.csv)) are shared under the same **CC BY-NC-SA 4.0** license (see [`docs/data_source_and_license.md`](docs/data_source_and_license.md)).
