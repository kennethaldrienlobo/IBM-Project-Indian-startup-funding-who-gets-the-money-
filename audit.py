import sys
import pandas as pd
import re
sys.stdout.reconfigure(encoding="utf-8")

df = pd.read_csv("data-startup_funding.csv", encoding="latin1")
df.columns = ["Sr_No","Date","Startup_Name","Industry_Vertical","SubVertical",
              "City_Location","Investors_Name","Investment_Type","Amount_USD","Remarks"]

print("=== 1. DUPLICATE ROWS ===")
print(f"  Exact duplicates: {df.duplicated().sum()}")

print("\n=== 2. DATE ISSUES ===")
dates_parsed = pd.to_datetime(df["Date"], dayfirst=True, errors="coerce")
bad_dates = df[dates_parsed.isna()]["Date"]
print(f"  Unparseable dates: {len(bad_dates)}")
for v in bad_dates.head(5):
    print(f"    {repr(v)}")

print("\n=== 3. AMOUNT ISSUES ===")
def try_parse(v):
    if pd.isna(v): return None
    cleaned = str(v).strip().replace(",","").replace(" ","")
    try:
        return float(cleaned)
    except:
        return "ERROR"

df["amt_parsed"] = df["Amount_USD"].apply(try_parse)
errors = df[df["amt_parsed"] == "ERROR"][["Startup_Name","Amount_USD"]]
print(f"  Unparseable amounts: {len(errors)}")
for _, r in errors.head(10).iterrows():
    print(f"    {r['Startup_Name']} -> {repr(r['Amount_USD'])}")

amt_num = pd.to_numeric(df["Amount_USD"].astype(str).str.replace(",","", regex=False), errors="coerce")
print(f"  Negative amounts: {(amt_num < 0).sum()}")
print(f"  Zero amounts    : {(amt_num == 0).sum()}")

print("\n=== 4. STARTUP NAME ISSUES ===")
url_names = df[df["Startup_Name"].astype(str).str.startswith("http", na=False)]
print(f"  URL as startup name: {len(url_names)}")
for v in url_names["Startup_Name"]:
    print(f"    {v}")
blank_names = df[df["Startup_Name"].astype(str).str.strip() == ""]
print(f"  Blank startup names: {len(blank_names)}")

print("\n=== 5. INVESTMENT TYPE ISSUES ===")
it = df["Investment_Type"].dropna().value_counts()
print(f"  Unique investment types: {len(it)}")
print("  All types:")
for k, v in it.items():
    print(f"    {repr(str(k).strip())} -> {v}")

print("\n=== 6. CITY NAME INCONSISTENCIES ===")
cities = df["City_Location"].dropna().str.strip().value_counts()
print("  Bangalore variants:")
for c, v in cities.items():
    if any(x in str(c).lower() for x in ["alore","ngaluru","glore"]):
        print(f"    {repr(c)} -> {v}")
print("  Delhi variants:")
for c, v in cities.items():
    if "delhi" in str(c).lower():
        print(f"    {repr(c)} -> {v}")
print("  Gurgaon variants:")
for c, v in cities.items():
    if any(x in str(c).lower() for x in ["urgaon","urugram"]):
        print(f"    {repr(c)} -> {v}")

print("\n=== 7. INDUSTRY INCONSISTENCIES ===")
ind = df["Industry_Vertical"].dropna().str.strip().value_counts()
print("  Ecommerce variants:")
for k, v in ind.items():
    if any(x in str(k).lower() for x in ["commerce","ecomm"]):
        print(f"    {repr(k)} -> {v}")
print("  Tech variants:")
for k, v in ind.items():
    if "tech" in str(k).lower():
        print(f"    {repr(k)} -> {v}")

print("\n=== 8. WHITESPACE / BOM ===")
print(f"  First column raw name: {repr(df.columns[0])}")
for col in ["Startup_Name","City_Location","Industry_Vertical"]:
    n = df[col].dropna().apply(lambda x: x != x.strip()).sum()
    if n > 0:
        print(f"  Whitespace issues in {col}: {n} rows")
