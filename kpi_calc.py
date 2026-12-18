import sys, pandas as pd, numpy as np
sys.stdout.reconfigure(encoding="utf-8")

df = pd.read_csv("data-startup_funding.csv", encoding="latin1")
df.columns = ["Sr_No","Date","Startup_Name","Industry_Vertical","SubVertical",
              "City_Location","Investors_Name","Investment_Type","Amount_USD","Remarks"]

df["Amount_USD"] = pd.to_numeric(
    df["Amount_USD"].astype(str).str.replace(",","",regex=False).str.strip(), errors="coerce")
df["Date"]  = pd.to_datetime(df["Date"], dayfirst=True, errors="coerce")
df["Year"]  = df["Date"].dt.year
df["Month"] = df["Date"].dt.month

amt = df["Amount_USD"].dropna()

# ── Funding KPIs ──────────────────────────────────────────────
print(f"Total Deals          : {len(df):,}")
print(f"Total Funding (USD)  : ${amt.sum():,.0f}")
print(f"Avg Deal Size        : ${amt.mean():,.0f}")
print(f"Median Deal Size     : ${amt.median():,.0f}")
print(f"Largest Deal         : ${amt.max():,.0f}")
print(f"Smallest Deal        : ${amt.min():,.0f}")
print(f"Deals with Amount    : {amt.count():,}  ({amt.count()/len(df)*100:.1f}%)")
print(f"Missing Amounts      : {df['Amount_USD'].isna().sum():,}  ({df['Amount_USD'].isna().sum()/len(df)*100:.1f}%)")

# ── Deal activity KPIs ───────────────────────────────────────
print(f"\nUnique Startups      : {df['Startup_Name'].nunique():,}")
print(f"Unique Industries    : {df['Industry_Vertical'].dropna().nunique():,}")
print(f"Unique Cities        : {df['City_Location'].dropna().nunique():,}")
print(f"Unique Investors     : {df['Investors_Name'].dropna().nunique():,}")
print(f"Unique Inv Types     : {df['Investment_Type'].dropna().nunique():,}")
print(f"Date Range           : {df['Date'].min().date()} to {df['Date'].max().date()}")
print(f"Years Covered        : {int(df['Year'].min())} - {int(df['Year'].max())}")

# ── Top performers ───────────────────────────────────────────
top_city    = df["City_Location"].value_counts().idxmax()
top_city_n  = df["City_Location"].value_counts().max()
top_ind     = df["Industry_Vertical"].value_counts().idxmax()
top_ind_n   = df["Industry_Vertical"].value_counts().max()
top_inv     = df["Investment_Type"].value_counts().idxmax()
top_inv_n   = df["Investment_Type"].value_counts().max()
top_start   = df.groupby("Startup_Name")["Amount_USD"].sum().idxmax()
top_start_v = df.groupby("Startup_Name")["Amount_USD"].sum().max()
peak_year   = int(df["Year"].value_counts().idxmax())
peak_year_n = df["Year"].value_counts().max()

print(f"\nTop City             : {top_city} ({top_city_n} deals)")
print(f"Top Industry         : {top_ind} ({top_ind_n} deals)")
print(f"Top Investment Type  : {top_inv} ({top_inv_n} deals)")
print(f"Most Funded Startup  : {top_start} (${top_start_v:,.0f})")
print(f"Peak Year            : {peak_year} ({peak_year_n} deals)")

# ── YoY growth ──────────────────────────────────────────────
yearly = df.groupby("Year")["Amount_USD"].sum().dropna().sort_index()
yoy = yearly.pct_change().dropna()
print(f"\nBest YoY Funding Growth : {yoy.idxmax()} ({yoy.max()*100:.1f}%)")
print(f"Worst YoY Drop          : {yoy.idxmin()} ({yoy.min()*100:.1f}%)")
