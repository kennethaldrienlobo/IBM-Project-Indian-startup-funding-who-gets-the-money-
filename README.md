# 📊 Indian Startup Funding — Data Analysis Project

> A complete end-to-end data analysis of Indian startup funding deals (2015–2020), built with Python and presented as a fully self-contained interactive HTML report.

---

## 👤 Student Details

| Field | Details |
|---|---|
| **Name** | Kenneth Aldrien Lobo |
| **Roll No.** | 26250147 |
| **Branch** | MCA |
| **Year** | 1st Year |
| **College** | St. Aloysious |
| **Date** | 19 / 12 / 2026 |

---

## 📁 Project Details

| Field | Details |
|---|---|
| **Title** | Online Retail Store Sales Data Analysis |
| **Data Source** | Kaggle |
| **Dataset Link** | [Indian Startup Funding – Kaggle](https://www.kaggle.com/datasets/sudalairajkumar/indian-startup-funding) |

---

## 📌 Project Overview

This project performs a full data analysis pipeline on the **Indian Startup Funding dataset**, covering:

- 🧹 Data cleaning & error detection
- 📊 Statistical analysis & KPIs
- 📈 Distribution analysis (histograms + box plots)
- 🔗 Correlation analysis (heatmap, scatter, grouped plots)
- 📉 Charts & visualisations
- 🤖 AI Assist — ask questions about the data using your Groq API key

The final output is a **single self-contained `results.html`** file that opens in any browser with no server required.

---

## 📂 Repository Structure

```
my-project/
│
├── data-startup_funding.csv          # Original raw dataset
├── data-startup_funding_clean.csv    # Cleaned dataset (output of clean_data.py)
│
├── analysis.py                       # Main analysis script — stats + 6 summary charts
├── clean_data.py                     # Detailed data cleaning with before/after stats
├── distribution_charts.py            # Histogram + box plot for every column
├── correlation_charts.py             # Heatmap, scatter, grouped box, stacked bar charts
├── kpi_calc.py                       # Computes all KPI values from the data
├── audit.py                          # Data quality audit script
│
├── build_report.py                   # Assembles all charts + data into results.html
├── results.html                      # ✅ Final interactive report (open in browser)
│
└── charts/
    ├── 01_top_industries.png
    ├── 02_top_cities.png
    ├── 03_investment_types.png
    ├── 04_top_startups.png
    ├── 05_monthly_trend.png
    ├── 06_yearly_funding.png
    ├── dist/                         # Distribution charts (histogram + boxplot per column)
    │   ├── d1_amount_dist.png
    │   ├── d2_year_dist.png
    │   ├── d3_month_dist.png
    │   ├── d4_invtype_dist.png
    │   ├── d5_city_dist.png
    │   └── d6_industry_dist.png
    └── corr/                         # Correlation charts
        ├── c1_heatmap.png
        ├── c2_amount_vs_year.png
        ├── c3_amount_vs_invtype.png
        ├── c4_amount_vs_city.png
        ├── c5_amount_vs_industry.png
        ├── c6_city_vs_invtype.png
        └── c7_industry_trend.png
```

---

## 🚀 How to Run

### 1. Install dependencies
```bash
pip install pandas matplotlib numpy
```

### 2. Run the full pipeline
```bash
# Step 1 — Clean the data
python clean_data.py

# Step 2 — Generate summary charts + statistics
python analysis.py

# Step 3 — Generate distribution charts
python distribution_charts.py

# Step 4 — Generate correlation charts
python correlation_charts.py

# Step 5 — Build the HTML report
python build_report.py
```

### 3. Open the report
```bash
# Windows
start results.html

# macOS
open results.html

# Linux
xdg-open results.html
```

> Or simply double-click `results.html` in your file explorer.

---

## 📊 Dataset Overview

| Property | Value |
|---|---|
| **Source** | Kaggle — Indian Startup Funding |
| **Total Records** | 3,044 rows |
| **Columns** | 10 |
| **Date Range** | January 2015 – January 2020 |
| **Geography** | India |

### Columns

| Column | Type | Description |
|---|---|---|
| Sr No | Unique/ID | Sequential row identifier |
| Date | Date | Date the funding deal was announced (DD/MM/YYYY) |
| Startup Name | Categorical | Name of the startup that received funding |
| Industry Vertical | Categorical | Broad industry sector (e.g. FinTech, E-Commerce) |
| SubVertical | Categorical | More specific niche within the industry |
| City Location | Categorical | Indian city where the startup is based |
| Investors Name | Categorical | Name(s) of the investor(s) or VC firms |
| Investment Type | Categorical | Stage of funding round (Seed, Series A, PE, etc.) |
| Amount in USD | Numerical | Total funding raised in USD |
| Remarks | Text | Optional notes — mostly empty |

---

## 🔑 Key Findings

### Funding Overview
| KPI | Value |
|---|---|
| Total Funding Raised | **$38.1 Billion USD** |
| Total Deals | **3,044** |
| Average Deal Size | **$18.4 Million** |
| Median Deal Size | **$1.7 Million** |
| Largest Single Deal | **$3.9 Billion** (Rapido Bike Taxi) |
| Smallest Deal | **$16,000** |

### Top Performers
| Category | Leader |
|---|---|
| Most Funded Startup | **Flipkart** — $4.06 Billion |
| Top City | **Bangalore** — 700 deals |
| Top Industry | **Consumer Internet** — 941 deals |
| Top Investment Type | **Private Equity** — 1,356 deals |
| Peak Year | **2016** — 993 deals |
| Best YoY Growth | **2017** — +172% |

---

## 🧹 Data Cleaning Summary

| Issue | Before | After | Action |
|---|---|---|---|
| Encoding noise (`\xc2\xa0`) | 69 cells | 0 | Stripped & re-decoded as UTF-8 |
| Malformed dates | 8 rows | 6 | Fixed 2 (separators, wrong year) |
| Non-numeric amounts | 18 rows | 0 | Replaced with NaN |
| URL as startup name | 1 row | 0 | Row removed |
| Investment type variants | 54 unique | 30 | Merged 25+ variants |
| City name variants | 112 unique | 80 | Bengaluru→Bangalore, etc. |
| Industry variants | 821 unique | 807 | E-Commerce, FinTech, Ed-Tech standardised |
| Duplicate rows | 0 | 0 | No action needed |

---

## 🤖 AI Assist Feature

The report includes a built-in **AI chat assistant** powered by [Groq](https://groq.com/).

**To use it:**
1. Get a free API key at [console.groq.com](https://console.groq.com)
2. Open `results.html` in a browser
3. Scroll to the **AI Assist** section
4. Paste your Groq API key and click **Connect**
5. Ask any question about the dataset and analysis

> Your API key stays in your browser and is only sent directly to Groq's servers. It is never stored or logged anywhere.

**Model used:** `llama3-8b-8192` (fast, free on Groq)

---

## 🛠️ Tech Stack

| Tool | Purpose |
|---|---|
| **Python 3** | Data processing & chart generation |
| **pandas** | Data loading, cleaning, aggregation |
| **matplotlib** | All chart generation |
| **numpy** | Numerical computations |
| **HTML / CSS / JavaScript** | Interactive report UI |
| **Groq API (LLaMA 3)** | AI Assist chat feature |

---

## 📄 License

This project is submitted as an academic assignment. Dataset credit: [Sudalai Rajkumar on Kaggle](https://www.kaggle.com/datasets/sudalairajkumar/indian-startup-funding).

---

*Made with ❤️ and IBM Bob*
