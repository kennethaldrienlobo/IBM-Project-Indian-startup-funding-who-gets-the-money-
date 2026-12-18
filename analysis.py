import sys
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import warnings
import os

sys.stdout.reconfigure(encoding="utf-8")
warnings.filterwarnings("ignore")

# ── Output folder ──────────────────────────────────────────────────────────────
os.makedirs("charts", exist_ok=True)

# ══════════════════════════════════════════════════════════════════════════════
# 1. LOAD
# ══════════════════════════════════════════════════════════════════════════════
df = pd.read_csv("data-startup_funding.csv", encoding="latin1")
print("=" * 60)
print("STARTUP FUNDING - DATA ANALYSIS REPORT")
print("=" * 60)

print(f"\n>> Raw shape  : {df.shape[0]} rows x {df.shape[1]} columns")
print(f">> Columns    : {list(df.columns)}")

# ══════════════════════════════════════════════════════════════════════════════
# 2. CLEAN
# ══════════════════════════════════════════════════════════════════════════════

# -- Standardise column names
df.columns = (
    df.columns.str.strip()
    .str.lower()
    .str.replace(r"[^a-z0-9]+", "_", regex=True)
    .str.strip("_")
)

# Rename to friendly names
df.rename(columns={
    "date_dd_mm_yyyy": "date",
    "startup_name":    "startup",
    "industry_vertical": "industry",
    "subvertical":     "subvertical",
    "city_location":   "city",
    "investors_name":  "investors",
    "investmentntype": "investment_type",
    "amount_in_usd":   "amount_usd",
}, inplace=True)

# -- Parse date
df["date"] = pd.to_datetime(df["date"], dayfirst=True, errors="coerce")
df["year"]  = df["date"].dt.year
df["month"] = df["date"].dt.to_period("M")

# -- Clean amount: remove commas, convert to numeric
def parse_amount(val):
    if pd.isna(val):
        return None
    val = str(val).strip().replace(",", "").replace(" ", "")
    try:
        return float(val)
    except ValueError:
        return None

df["amount_usd"] = df["amount_usd"].apply(parse_amount)

# -- Drop rows where startup name looks like a URL
df = df[~df["startup"].astype(str).str.startswith("http", na=False)]

# -- Strip whitespace from text columns
for col in ["startup", "industry", "city", "investment_type"]:
    df[col] = df[col].astype(str).str.strip().str.title()

# -- Replace blank / "nan" strings
df.replace({"Nan": None, "nan": None, "": None}, inplace=True)

print(f"\n>> After cleaning : {df.shape[0]} rows")
print(f">> Missing amounts: {df['amount_usd'].isna().sum()} rows (kept for counts)")

# ============================================================
# 3. DESCRIPTIVE STATISTICS
# ============================================================
print("\n" + "-" * 60)
print("DESCRIPTIVE STATISTICS  (Amount in USD)")
print("-" * 60)
stats = df["amount_usd"].describe()
for label, val in stats.items():
    print(f"  {label:<10}: ${val:>20,.0f}")

print(f"\n  Total funding raised : ${df['amount_usd'].sum():>20,.0f}")
print(f"  Deals with known $   : {df['amount_usd'].notna().sum()}")

print("\n" + "-" * 60)
print("TOP 10 INDUSTRIES by number of deals")
print("-" * 60)
top_ind = df["industry"].value_counts().head(10)
for ind, cnt in top_ind.items():
    print(f"  {ind:<35} {cnt:>5} deals")

print("\n" + "-" * 60)
print("TOP 10 CITIES by number of deals")
print("-" * 60)
top_city = df["city"].value_counts().head(10)
for city, cnt in top_city.items():
    print(f"  {city:<35} {cnt:>5} deals")

print("\n" + "-" * 60)
print("INVESTMENT TYPE breakdown")
print("-" * 60)
inv_type = df["investment_type"].value_counts()
for t, cnt in inv_type.items():
    print(f"  {t:<35} {cnt:>5}")

print("\n" + "-" * 60)
print("TOP 10 FUNDED STARTUPS  (by total amount)")
print("-" * 60)
top_start = (
    df.groupby("startup")["amount_usd"]
    .sum()
    .dropna()
    .sort_values(ascending=False)
    .head(10)
)
for name, amt in top_start.items():
    print(f"  {name:<35} ${amt:>18,.0f}")

# ══════════════════════════════════════════════════════════════════════════════
# 4. CHARTS
# ══════════════════════════════════════════════════════════════════════════════
plt.style.use("seaborn-v0_8-whitegrid")
COLORS = plt.cm.tab10.colors

# ── Chart 1 : Top 10 Industries by number of deals ───────────────────────────
fig, ax = plt.subplots(figsize=(10, 6))
top_ind.sort_values().plot(kind="barh", ax=ax, color=COLORS[0])
ax.set_title("Top 10 Industries by Number of Deals", fontsize=14, fontweight="bold")
ax.set_xlabel("Number of Deals")
ax.set_ylabel("")
plt.tight_layout()
plt.savefig("charts/01_top_industries.png", dpi=150)
plt.close()
print("\n[OK] Chart saved: charts/01_top_industries.png")

# ── Chart 2 : Top 10 Cities by deals ─────────────────────────────────────────
fig, ax = plt.subplots(figsize=(10, 6))
top_city.sort_values().plot(kind="barh", ax=ax, color=COLORS[1])
ax.set_title("Top 10 Cities by Number of Deals", fontsize=14, fontweight="bold")
ax.set_xlabel("Number of Deals")
ax.set_ylabel("")
plt.tight_layout()
plt.savefig("charts/02_top_cities.png", dpi=150)
plt.close()
print("[OK] Chart saved: charts/02_top_cities.png")

# ── Chart 3 : Investment Type Distribution (Pie) ──────────────────────────────
fig, ax = plt.subplots(figsize=(8, 8))
inv_type.head(8).plot(
    kind="pie", ax=ax, autopct="%1.1f%%",
    colors=COLORS[:8], startangle=140, pctdistance=0.82
)
ax.set_title("Investment Type Distribution", fontsize=14, fontweight="bold")
ax.set_ylabel("")
plt.tight_layout()
plt.savefig("charts/03_investment_types.png", dpi=150)
plt.close()
print("[OK] Chart saved: charts/03_investment_types.png")

# ── Chart 4 : Top 10 Funded Startups (bar) ───────────────────────────────────
fig, ax = plt.subplots(figsize=(11, 6))
top_start.sort_values().plot(kind="barh", ax=ax, color=COLORS[2])
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x/1e6:.0f}M"))
ax.set_title("Top 10 Funded Startups (Total USD)", fontsize=14, fontweight="bold")
ax.set_xlabel("Total Funding (USD)")
ax.set_ylabel("")
plt.tight_layout()
plt.savefig("charts/04_top_startups.png", dpi=150)
plt.close()
print("[OK] Chart saved: charts/04_top_startups.png")

# ── Chart 5 : Monthly Deal Volume (line) ─────────────────────────────────────
monthly = df.groupby("month").size().reset_index(name="deals")
monthly["month_str"] = monthly["month"].astype(str)

fig, ax = plt.subplots(figsize=(13, 5))
ax.plot(monthly["month_str"], monthly["deals"], marker="o", color=COLORS[3], linewidth=2)
ax.fill_between(monthly["month_str"], monthly["deals"], alpha=0.15, color=COLORS[3])
ax.set_title("Monthly Deal Volume Over Time", fontsize=14, fontweight="bold")
ax.set_xlabel("Month")
ax.set_ylabel("Number of Deals")
step = max(1, len(monthly) // 12)
ax.set_xticks(monthly["month_str"][::step])
ax.tick_params(axis="x", rotation=45)
plt.tight_layout()
plt.savefig("charts/05_monthly_trend.png", dpi=150)
plt.close()
print("[OK] Chart saved: charts/05_monthly_trend.png")

# ── Chart 6 : Yearly Total Funding (bar) ─────────────────────────────────────
yearly_amt = df.groupby("year")["amount_usd"].sum().dropna()
fig, ax = plt.subplots(figsize=(9, 5))
yearly_amt.plot(kind="bar", ax=ax, color=COLORS[4], edgecolor="white")
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x/1e9:.1f}B"))
ax.set_title("Yearly Total Funding (USD)", fontsize=14, fontweight="bold")
ax.set_xlabel("Year")
ax.set_ylabel("Total Funding")
ax.tick_params(axis="x", rotation=0)
plt.tight_layout()
plt.savefig("charts/06_yearly_funding.png", dpi=150)
plt.close()
print("[OK] Chart saved: charts/06_yearly_funding.png")

print("\n" + "=" * 60)
print("ANALYSIS COMPLETE - all charts saved in /charts folder")
print("=" * 60)
