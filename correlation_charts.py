import sys
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import os
import warnings

sys.stdout.reconfigure(encoding="utf-8")
warnings.filterwarnings("ignore")
os.makedirs("charts/corr", exist_ok=True)

# ── Load & prepare ─────────────────────────────────────────────────────────────
df = pd.read_csv("data-startup_funding.csv", encoding="latin1")
df.columns = ["Sr_No","Date","Startup_Name","Industry_Vertical","SubVertical",
              "City_Location","Investors_Name","Investment_Type","Amount_USD","Remarks"]

df["Amount_USD"] = pd.to_numeric(
    df["Amount_USD"].astype(str).str.replace(",","",regex=False).str.strip(),
    errors="coerce"
)
df["Date"]  = pd.to_datetime(df["Date"], dayfirst=True, errors="coerce")
df["Year"]  = df["Date"].dt.year
df["Month"] = df["Date"].dt.month
df["log_amount"] = np.log10(df["Amount_USD"].clip(lower=1))

# Normalise city & industry top variants
df["City_Location"] = df["City_Location"].astype(str).str.strip()
df.loc[df["City_Location"].str.lower() == "bengaluru",  "City_Location"] = "Bangalore"
df.loc[df["City_Location"].str.lower() == "gurugram",   "City_Location"] = "Gurgaon"
df.loc[df["City_Location"].str.lower() == "nw delhi",   "City_Location"] = "New Delhi"

plt.style.use("seaborn-v0_8-whitegrid")

# ═══════════════════════════════════════════════════════════════
# C1. Numerical correlation heatmap  (Amount × Year × Month)
# ═══════════════════════════════════════════════════════════════
num_df = df[["log_amount","Year","Month"]].dropna()
corr = num_df.corr()

fig, ax = plt.subplots(figsize=(6, 5))
labels = ["log(Amount)", "Year", "Month"]
n = len(labels)
im = ax.imshow(corr.values, cmap="RdBu_r", vmin=-1, vmax=1, aspect="auto")
plt.colorbar(im, ax=ax, fraction=0.046, pad=0.04)
ax.set_xticks(range(n)); ax.set_xticklabels(labels, fontsize=11)
ax.set_yticks(range(n)); ax.set_yticklabels(labels, fontsize=11)
for i in range(n):
    for j in range(n):
        val = corr.values[i, j]
        color = "white" if abs(val) > 0.5 else "#1f2328"
        ax.text(j, i, f"{val:.2f}", ha="center", va="center", fontsize=12, fontweight="bold", color=color)
ax.set_title("Numerical Correlation Heatmap\n(log Amount, Year, Month)", fontsize=12, fontweight="bold")
plt.tight_layout()
plt.savefig("charts/corr/c1_heatmap.png", dpi=150, bbox_inches="tight")
plt.close()
print("[OK] c1_heatmap.png")

# ═══════════════════════════════════════════════════════════════
# C2. Amount vs Year — scatter + trend line
# ═══════════════════════════════════════════════════════════════
sc_df = df[["Year","log_amount"]].dropna()
fig, ax = plt.subplots(figsize=(10, 5))
ax.scatter(sc_df["Year"] + np.random.uniform(-0.3,0.3,len(sc_df)),
           sc_df["log_amount"], alpha=0.25, s=15, color="#3b82d4", linewidths=0)
# trend line
z = np.polyfit(sc_df["Year"], sc_df["log_amount"], 1)
p = np.poly1d(z)
xr = np.linspace(sc_df["Year"].min(), sc_df["Year"].max(), 100)
ax.plot(xr, p(xr), color="#e55", linewidth=2, label=f"Trend (slope={z[0]:+.3f})")
ax.set_xlabel("Year")
ax.set_ylabel("log10(Amount USD)")
ax.set_title("Amount in USD vs Year  (scatter + trend)", fontsize=13, fontweight="bold")
ax.legend()
plt.tight_layout()
plt.savefig("charts/corr/c2_amount_vs_year.png", dpi=150, bbox_inches="tight")
plt.close()
print("[OK] c2_amount_vs_year.png")

# ═══════════════════════════════════════════════════════════════
# C3. Amount vs Investment Type — grouped box plot
# ═══════════════════════════════════════════════════════════════
top_inv = df["Investment_Type"].value_counts().head(8).index.tolist()
inv_df  = df[df["Investment_Type"].isin(top_inv)][["Investment_Type","log_amount"]].dropna()

groups   = [inv_df[inv_df["Investment_Type"]==t]["log_amount"].values for t in top_inv]
labels_i = [t.replace(" ","\n") if len(t)>12 else t for t in top_inv]

fig, ax = plt.subplots(figsize=(13, 6))
bp = ax.boxplot(groups, patch_artist=True, notch=False,
                medianprops=dict(color="#15803d", linewidth=2.5),
                flierprops=dict(marker="o", color="#e55", alpha=0.3, markersize=3))
colors = ["#dbeafe","#dcfce7","#fef9c3","#fee2e2","#ede9fe","#cffafe","#fce7f3","#ffedd5"]
for patch, c in zip(bp["boxes"], colors):
    patch.set_facecolor(c)
ax.set_xticklabels(labels_i, fontsize=9)
ax.set_ylabel("log10(Amount USD)")
ax.set_title("Amount Distribution by Investment Type", fontsize=13, fontweight="bold")
# annotate medians
for i, grp in enumerate(groups):
    med = np.median(grp)
    ax.text(i+1, med+0.05, f"{10**med/1e6:.1f}M", ha="center", va="bottom",
            fontsize=8, color="#15803d", fontweight="bold")
plt.tight_layout()
plt.savefig("charts/corr/c3_amount_vs_invtype.png", dpi=150, bbox_inches="tight")
plt.close()
print("[OK] c3_amount_vs_invtype.png")

# ═══════════════════════════════════════════════════════════════
# C4. Amount vs City — grouped box plot (top 8)
# ═══════════════════════════════════════════════════════════════
top_cities = df["City_Location"].value_counts().head(8).index.tolist()
city_df    = df[df["City_Location"].isin(top_cities)][["City_Location","log_amount"]].dropna()

groups_c  = [city_df[city_df["City_Location"]==c]["log_amount"].values for c in top_cities]

fig, ax = plt.subplots(figsize=(13, 6))
bp = ax.boxplot(groups_c, patch_artist=True, notch=False,
                medianprops=dict(color="#0e7490", linewidth=2.5),
                flierprops=dict(marker="o", color="#e55", alpha=0.3, markersize=3))
for patch in bp["boxes"]:
    patch.set_facecolor("#cffafe")
ax.set_xticklabels(top_cities, fontsize=10, rotation=20, ha="right")
ax.set_ylabel("log10(Amount USD)")
ax.set_title("Amount Distribution by City", fontsize=13, fontweight="bold")
for i, grp in enumerate(groups_c):
    med = np.median(grp)
    ax.text(i+1, med+0.05, f"{10**med/1e6:.1f}M", ha="center", va="bottom",
            fontsize=8, color="#0e7490", fontweight="bold")
plt.tight_layout()
plt.savefig("charts/corr/c4_amount_vs_city.png", dpi=150, bbox_inches="tight")
plt.close()
print("[OK] c4_amount_vs_city.png")

# ═══════════════════════════════════════════════════════════════
# C5. Amount vs Industry — grouped box plot (top 8)
# ═══════════════════════════════════════════════════════════════
top_ind = df["Industry_Vertical"].value_counts().head(8).index.tolist()
ind_df  = df[df["Industry_Vertical"].isin(top_ind)][["Industry_Vertical","log_amount"]].dropna()

groups_in  = [ind_df[ind_df["Industry_Vertical"]==i]["log_amount"].values for i in top_ind]
labels_in  = [i.replace(" ","\n") if len(i)>12 else i for i in top_ind]

fig, ax = plt.subplots(figsize=(13, 6))
bp = ax.boxplot(groups_in, patch_artist=True, notch=False,
                medianprops=dict(color="#be185d", linewidth=2.5),
                flierprops=dict(marker="o", color="#e55", alpha=0.3, markersize=3))
for patch in bp["boxes"]:
    patch.set_facecolor("#fce7f3")
ax.set_xticklabels(labels_in, fontsize=9, rotation=20, ha="right")
ax.set_ylabel("log10(Amount USD)")
ax.set_title("Amount Distribution by Industry Vertical", fontsize=13, fontweight="bold")
for i, grp in enumerate(groups_in):
    med = np.median(grp)
    ax.text(i+1, med+0.05, f"{10**med/1e6:.1f}M", ha="center", va="bottom",
            fontsize=8, color="#be185d", fontweight="bold")
plt.tight_layout()
plt.savefig("charts/corr/c5_amount_vs_industry.png", dpi=150, bbox_inches="tight")
plt.close()
print("[OK] c5_amount_vs_industry.png")

# ═══════════════════════════════════════════════════════════════
# C6. Deal count: City vs Investment Type — stacked bar
# ═══════════════════════════════════════════════════════════════
top5_cities = df["City_Location"].value_counts().head(5).index.tolist()
top4_inv    = df["Investment_Type"].value_counts().head(4).index.tolist()

pivot = (df[df["City_Location"].isin(top5_cities) & df["Investment_Type"].isin(top4_inv)]
         .groupby(["City_Location","Investment_Type"])
         .size()
         .unstack(fill_value=0)
         [top4_inv])

fig, ax = plt.subplots(figsize=(11, 6))
bar_colors = ["#3b82d4","#15803d","#d97706","#be185d"]
pivot.plot(kind="bar", stacked=True, ax=ax, color=bar_colors, edgecolor="white", linewidth=0.5)
ax.set_title("Deal Count: Top 5 Cities × Top 4 Investment Types", fontsize=13, fontweight="bold")
ax.set_xlabel("City")
ax.set_ylabel("Number of Deals")
ax.tick_params(axis="x", rotation=0)
ax.legend(title="Investment Type", bbox_to_anchor=(1.01, 1), loc="upper left", fontsize=9)
plt.tight_layout()
plt.savefig("charts/corr/c6_city_vs_invtype.png", dpi=150, bbox_inches="tight")
plt.close()
print("[OK] c6_city_vs_invtype.png")

# ═══════════════════════════════════════════════════════════════
# C7. Yearly funding total by top 4 industries — line chart
# ═══════════════════════════════════════════════════════════════
top4_ind = df["Industry_Vertical"].value_counts().head(4).index.tolist()
trend_df = (df[df["Industry_Vertical"].isin(top4_ind)]
            .groupby(["Year","Industry_Vertical"])["Amount_USD"]
            .sum()
            .reset_index())

fig, ax = plt.subplots(figsize=(11, 5))
ind_colors = ["#3b82d4","#15803d","#d97706","#be185d"]
for col, ind in zip(ind_colors, top4_ind):
    sub = trend_df[trend_df["Industry_Vertical"] == ind].sort_values("Year")
    ax.plot(sub["Year"], sub["Amount_USD"]/1e6, marker="o", linewidth=2,
            color=col, label=ind)
ax.set_xlabel("Year")
ax.set_ylabel("Total Funding (USD Millions)")
ax.set_title("Yearly Funding Trend: Top 4 Industries", fontsize=13, fontweight="bold")
ax.legend(fontsize=9)
plt.tight_layout()
plt.savefig("charts/corr/c7_industry_trend.png", dpi=150, bbox_inches="tight")
plt.close()
print("[OK] c7_industry_trend.png")

print("\nAll correlation charts saved in charts/corr/")
