import sys
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import os
import warnings

sys.stdout.reconfigure(encoding="utf-8")
warnings.filterwarnings("ignore")
os.makedirs("charts/dist", exist_ok=True)

# ── Load & clean ───────────────────────────────────────────────────────────────
df = pd.read_csv("data-startup_funding.csv", encoding="latin1")
df.columns = ["Sr_No","Date","Startup_Name","Industry_Vertical","SubVertical",
              "City_Location","Investors_Name","Investment_Type","Amount_USD","Remarks"]

# Parse amount
df["Amount_USD"] = (
    df["Amount_USD"].astype(str)
    .str.replace(",", "", regex=False)
    .str.strip()
)
df["Amount_USD"] = pd.to_numeric(df["Amount_USD"], errors="coerce")

# Parse date -> year, month_num
df["Date"] = pd.to_datetime(df["Date"], dayfirst=True, errors="coerce")
df["Year"]  = df["Date"].dt.year
df["Month"] = df["Date"].dt.month

STYLE = "seaborn-v0_8-whitegrid"
plt.style.use(STYLE)
C = "#3b82d4"
C2 = "#7c5cd8"

# ═══════════════════════════════════════════════════════════════
# 1. AMOUNT IN USD — Histogram (log scale) + Box plot
# ═══════════════════════════════════════════════════════════════
amt = df["Amount_USD"].dropna()
amt_log = np.log10(amt[amt > 0])

fig, axes = plt.subplots(1, 2, figsize=(14, 5))
fig.suptitle("Amount in USD — Distribution", fontsize=14, fontweight="bold", y=1.01)

# Histogram (log-transformed)
axes[0].hist(amt_log, bins=40, color=C, edgecolor="white", linewidth=0.5)
axes[0].set_title("Histogram (log10 scale)", fontsize=12)
axes[0].set_xlabel("log10(Amount USD)")
axes[0].set_ylabel("Number of Deals")
axes[0].axvline(amt_log.mean(), color="#e55", linestyle="--", linewidth=1.5, label=f"Mean: {amt_log.mean():.2f}")
axes[0].axvline(amt_log.median(), color="#15803d", linestyle="--", linewidth=1.5, label=f"Median: {amt_log.median():.2f}")
axes[0].legend(fontsize=9)

# Box plot
bp = axes[1].boxplot(amt_log, vert=True, patch_artist=True,
                     boxprops=dict(facecolor="#dbeafe", color=C),
                     medianprops=dict(color="#15803d", linewidth=2),
                     whiskerprops=dict(color=C),
                     capprops=dict(color=C),
                     flierprops=dict(marker="o", color="#e55", alpha=0.4, markersize=3))
axes[1].set_title("Box Plot (log10 scale)", fontsize=12)
axes[1].set_ylabel("log10(Amount USD)")
axes[1].set_xticks([])

plt.tight_layout()
plt.savefig("charts/dist/d1_amount_dist.png", dpi=150, bbox_inches="tight")
plt.close()
print("[OK] charts/dist/d1_amount_dist.png")

# ═══════════════════════════════════════════════════════════════
# 2. YEAR — Histogram + Box plot
# ═══════════════════════════════════════════════════════════════
yr = df["Year"].dropna()

fig, axes = plt.subplots(1, 2, figsize=(14, 5))
fig.suptitle("Year — Distribution", fontsize=14, fontweight="bold", y=1.01)

years = sorted(yr.unique())
counts = [int((yr == y).sum()) for y in years]
axes[0].bar([str(int(y)) for y in years], counts, color=C, edgecolor="white", linewidth=0.5)
axes[0].set_title("Deals per Year (Histogram)", fontsize=12)
axes[0].set_xlabel("Year")
axes[0].set_ylabel("Number of Deals")
axes[0].tick_params(axis="x", rotation=45)

axes[1].boxplot(yr, vert=True, patch_artist=True,
                boxprops=dict(facecolor="#dbeafe", color=C),
                medianprops=dict(color="#15803d", linewidth=2),
                whiskerprops=dict(color=C),
                capprops=dict(color=C),
                flierprops=dict(marker="o", color="#e55", alpha=0.4, markersize=3))
axes[1].set_title("Box Plot — Year", fontsize=12)
axes[1].set_ylabel("Year")
axes[1].set_xticks([])

plt.tight_layout()
plt.savefig("charts/dist/d2_year_dist.png", dpi=150, bbox_inches="tight")
plt.close()
print("[OK] charts/dist/d2_year_dist.png")

# ═══════════════════════════════════════════════════════════════
# 3. MONTH — Histogram + Box plot
# ═══════════════════════════════════════════════════════════════
mo = df["Month"].dropna()
month_labels = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]

fig, axes = plt.subplots(1, 2, figsize=(14, 5))
fig.suptitle("Month — Distribution of Deals", fontsize=14, fontweight="bold", y=1.01)

mo_counts = [int((mo == m).sum()) for m in range(1, 13)]
axes[0].bar(month_labels, mo_counts, color=C2, edgecolor="white", linewidth=0.5)
axes[0].set_title("Deals per Month (Histogram)", fontsize=12)
axes[0].set_xlabel("Month")
axes[0].set_ylabel("Number of Deals")

axes[1].boxplot(mo, vert=True, patch_artist=True,
                boxprops=dict(facecolor="#ede9fe", color=C2),
                medianprops=dict(color="#15803d", linewidth=2),
                whiskerprops=dict(color=C2),
                capprops=dict(color=C2),
                flierprops=dict(marker="o", color="#e55", alpha=0.4, markersize=3))
axes[1].set_title("Box Plot — Month", fontsize=12)
axes[1].set_ylabel("Month (1=Jan, 12=Dec)")
axes[1].set_xticks([])

plt.tight_layout()
plt.savefig("charts/dist/d3_month_dist.png", dpi=150, bbox_inches="tight")
plt.close()
print("[OK] charts/dist/d3_month_dist.png")

# ═══════════════════════════════════════════════════════════════
# 4. INVESTMENT TYPE — Bar (top 10) + Box plot of amounts by type
# ═══════════════════════════════════════════════════════════════
inv_counts = df["Investment_Type"].value_counts().head(10)

fig, axes = plt.subplots(1, 2, figsize=(16, 6))
fig.suptitle("Investment Type — Distribution", fontsize=14, fontweight="bold", y=1.01)

inv_counts.sort_values().plot(kind="barh", ax=axes[0], color="#15803d", edgecolor="white")
axes[0].set_title("Top 10 Investment Types (Deal Count)", fontsize=12)
axes[0].set_xlabel("Number of Deals")
axes[0].set_ylabel("")

# Box plot of log amounts per top investment type
top_types = inv_counts.index.tolist()[:6]
box_data = []
box_labels = []
for t in top_types:
    vals = df[df["Investment_Type"] == t]["Amount_USD"].dropna()
    vals = np.log10(vals[vals > 0])
    if len(vals) >= 5:
        box_data.append(vals)
        box_labels.append(t.replace(" ", "\n") if len(t) > 12 else t)

bp = axes[1].boxplot(box_data, patch_artist=True,
                     boxprops=dict(facecolor="#dcfce7"),
                     medianprops=dict(color="#15803d", linewidth=2),
                     flierprops=dict(marker="o", color="#e55", alpha=0.3, markersize=3))
axes[1].set_xticklabels(box_labels, fontsize=9)
axes[1].set_title("Amount Distribution by Investment Type (log10)", fontsize=12)
axes[1].set_ylabel("log10(Amount USD)")

plt.tight_layout()
plt.savefig("charts/dist/d4_invtype_dist.png", dpi=150, bbox_inches="tight")
plt.close()
print("[OK] charts/dist/d4_invtype_dist.png")

# ═══════════════════════════════════════════════════════════════
# 5. CITY — Top 10 bar + Box plot of amounts by city
# ═══════════════════════════════════════════════════════════════
city_counts = df["City_Location"].value_counts().head(10)

fig, axes = plt.subplots(1, 2, figsize=(16, 6))
fig.suptitle("City Location — Distribution", fontsize=14, fontweight="bold", y=1.01)

city_counts.sort_values().plot(kind="barh", ax=axes[0], color="#0e7490", edgecolor="white")
axes[0].set_title("Top 10 Cities (Deal Count)", fontsize=12)
axes[0].set_xlabel("Number of Deals")
axes[0].set_ylabel("")

top_cities = city_counts.index.tolist()[:6]
box_data_c = []
box_labels_c = []
for c in top_cities:
    vals = df[df["City_Location"] == c]["Amount_USD"].dropna()
    vals = np.log10(vals[vals > 0])
    if len(vals) >= 5:
        box_data_c.append(vals)
        box_labels_c.append(c)

axes[1].boxplot(box_data_c, patch_artist=True,
                boxprops=dict(facecolor="#cffafe"),
                medianprops=dict(color="#0e7490", linewidth=2),
                flierprops=dict(marker="o", color="#e55", alpha=0.3, markersize=3))
axes[1].set_xticklabels(box_labels_c, fontsize=9, rotation=20, ha="right")
axes[1].set_title("Amount Distribution by City (log10)", fontsize=12)
axes[1].set_ylabel("log10(Amount USD)")

plt.tight_layout()
plt.savefig("charts/dist/d5_city_dist.png", dpi=150, bbox_inches="tight")
plt.close()
print("[OK] charts/dist/d5_city_dist.png")

# ═══════════════════════════════════════════════════════════════
# 6. INDUSTRY — Top 10 bar + Box plot of amounts by industry
# ═══════════════════════════════════════════════════════════════
ind_counts = df["Industry_Vertical"].value_counts().head(10)

fig, axes = plt.subplots(1, 2, figsize=(16, 6))
fig.suptitle("Industry Vertical — Distribution", fontsize=14, fontweight="bold", y=1.01)

ind_counts.sort_values().plot(kind="barh", ax=axes[0], color="#be185d", edgecolor="white")
axes[0].set_title("Top 10 Industries (Deal Count)", fontsize=12)
axes[0].set_xlabel("Number of Deals")
axes[0].set_ylabel("")

top_inds = ind_counts.index.tolist()[:6]
box_data_i = []
box_labels_i = []
for i in top_inds:
    vals = df[df["Industry_Vertical"] == i]["Amount_USD"].dropna()
    vals = np.log10(vals[vals > 0])
    if len(vals) >= 5:
        box_data_i.append(vals)
        box_labels_i.append(i.replace(" ", "\n") if len(i) > 12 else i)

axes[1].boxplot(box_data_i, patch_artist=True,
                boxprops=dict(facecolor="#fce7f3"),
                medianprops=dict(color="#be185d", linewidth=2),
                flierprops=dict(marker="o", color="#e55", alpha=0.3, markersize=3))
axes[1].set_xticklabels(box_labels_i, fontsize=9, rotation=20, ha="right")
axes[1].set_title("Amount Distribution by Industry (log10)", fontsize=12)
axes[1].set_ylabel("log10(Amount USD)")

plt.tight_layout()
plt.savefig("charts/dist/d6_industry_dist.png", dpi=150, bbox_inches="tight")
plt.close()
print("[OK] charts/dist/d6_industry_dist.png")

print("\nAll distribution charts saved in charts/dist/")
