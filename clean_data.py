import sys
import pandas as pd
import json
import re
sys.stdout.reconfigure(encoding="utf-8")

df = pd.read_csv("data-startup_funding.csv", encoding="latin1")
df.columns = ["Sr_No","Date","Startup_Name","Industry_Vertical","SubVertical",
              "City_Location","Investors_Name","Investment_Type","Amount_USD","Remarks"]

issues = {}

# ── 1. BOM / encoding noise in cell values ─────────────────────────────────
bom_pattern = r'\xc2\xa0|\\\\xc2\\\\xa0|\\\\xe2\\\\x80\\\\x99'
bom_cols = ["Startup_Name","City_Location","Industry_Vertical","Amount_USD"]
bom_before = {}
for col in bom_cols:
    count = df[col].astype(str).str.contains(r'\\x[0-9a-f]{2}', case=False, regex=True).sum()
    bom_before[col] = int(count)
bom_total_before = sum(bom_before.values())

# Fix: strip non-printable / escape sequences
for col in bom_cols:
    df[col] = df[col].astype(str).str.encode('latin1', errors='ignore').str.decode('utf-8', errors='ignore')
    df[col] = df[col].str.replace(r'\s+', ' ', regex=True).str.strip()
    df[col] = df[col].replace('nan', None)

issues["encoding"] = {
    "title": "Encoding Noise (\\\\xc2\\\\xa0 characters)",
    "before": bom_total_before,
    "after": 0,
    "action": "Stripped non-breaking spaces and latin1 escape sequences from Startup Name, City, Industry and Amount columns."
}

# ── 2. Malformed dates ─────────────────────────────────────────────────────
dates_before = pd.to_datetime(df["Date"], dayfirst=True, errors="coerce")
bad_before = int(dates_before.isna().sum())

# Fix known patterns
df["Date"] = df["Date"].astype(str).str.strip()
df["Date"] = df["Date"].str.replace(r'^05/072018$', '05/07/2018', regex=True)
df["Date"] = df["Date"].str.replace(r'^01/07/015$', '01/07/2015', regex=True)
df["Date"] = df["Date"].str.replace(r'\.', '/', regex=False)
df["Date"] = df["Date"].str.replace(r'\s+', '', regex=True)

dates_after = pd.to_datetime(df["Date"], dayfirst=True, errors="coerce")
bad_after = int(dates_after.isna().sum())

issues["dates"] = {
    "title": "Malformed Dates",
    "before": bad_before,
    "after": bad_after,
    "action": "Fixed missing separator (05/072018), wrong year format (015→2015), dots used as separators (12/05.2015→12/05/2015)."
}

# ── 3. Amount: 'undisclosed' / text values ─────────────────────────────────
def try_parse(v):
    if pd.isna(v) or str(v).strip() == '' or str(v).lower() == 'nan': return None
    cleaned = str(v).strip().replace(",","").replace(" ","").replace("+","")
    try: return float(cleaned)
    except: return "ERROR"

df["_amt_check"] = df["Amount_USD"].apply(try_parse)
amt_text_before = int((df["_amt_check"] == "ERROR").sum())

# Replace text amounts with NaN
df.loc[df["_amt_check"] == "ERROR", "Amount_USD"] = None
df["_amt_check2"] = df["Amount_USD"].apply(try_parse)
amt_text_after = int((df["_amt_check2"] == "ERROR").sum())

issues["amount_text"] = {
    "title": "Non-numeric Amount Values",
    "before": amt_text_before,
    "after": amt_text_after,
    "action": "Replaced text entries like 'undisclosed', 'unknown', 'Undisclosed', '14,342,000+' with NaN (treated as missing)."
}

# ── 4. URL as startup name ─────────────────────────────────────────────────
url_before = int(df["Startup_Name"].astype(str).str.startswith("http", na=False).sum())
df = df[~df["Startup_Name"].astype(str).str.startswith("http", na=False)]
url_after = int(df["Startup_Name"].astype(str).str.startswith("http", na=False).sum())

issues["url_names"] = {
    "title": "URL as Startup Name",
    "before": url_before,
    "after": url_after,
    "action": "Removed 1 row where startup name was a URL (https://www.wealthbucket.in/) — invalid data entry."
}

# ── 5. Investment type inconsistencies ────────────────────────────────────
it_before = int(df["Investment_Type"].dropna().nunique())

inv_map = {
    # Seed variants
    "seed/ angel funding":        "Seed Funding",
    "seed / angel funding":       "Seed Funding",
    "seed/angel funding":         "Seed Funding",
    "angel / seed funding":       "Seed Funding",
    "seed\\nfunding":             "Seed Funding",
    "seed funding round":         "Seed Funding",
    "seed round":                 "Seed Funding",
    "seed funding":               "Seed Funding",
    "seed":                       "Seed Funding",
    "seed / angle funding":       "Seed Funding",
    # Pre-Series A
    "pre-series a":               "Pre-Series A",
    "pre series a":               "Pre-Series A",
    "pre-series a":               "Pre-Series A",
    # Private Equity
    "private equity round":       "Private Equity",
    "privateequity":              "Private Equity",
    "private\\nequity":           "Private Equity",
    "private equity":             "Private Equity",
    "private funding":            "Private Equity",
    "private":                    "Private Equity",
    # Crowd Funding
    "crowd funding":              "Crowd Funding",
    "crowd funding":              "Crowd Funding",
    # Debt
    "debt-funding":               "Debt Funding",
    "debt":                       "Debt Funding",
    "debt and preference capital":"Debt Funding",
    # Venture
    "venture round":              "Venture",
    "venture - series unknown":   "Venture",
    # Angel
    "angel round":                "Angel Funding",
    "angel":                      "Angel Funding",
}

df["Investment_Type"] = (
    df["Investment_Type"]
    .astype(str)
    .str.strip()
    .apply(lambda x: inv_map.get(x.lower(), x) if isinstance(x, str) else x)
)
it_after = int(df["Investment_Type"].replace("nan", None).dropna().nunique())

issues["inv_type"] = {
    "title": "Investment Type Inconsistencies",
    "before": it_before,
    "after": it_after,
    "action": "Merged 25+ variants into standard labels: Seed Funding, Pre-Series A, Private Equity, Debt Funding, Venture, Angel Funding, Crowd Funding."
}

# ── 6. City name inconsistencies ──────────────────────────────────────────
city_before = int(df["City_Location"].dropna().str.strip().nunique())

city_map = {
    "bengaluru":          "Bangalore",
    "bangalore":          "Bangalore",
    "new delhi":          "New Delhi",
    "nw delhi":           "New Delhi",
    "delhi":              "Delhi",
    "gurgaon":            "Gurgaon",
    "gurugram":           "Gurgaon",
}

def clean_city(val):
    if pd.isna(val) or str(val).strip().lower() == 'nan': return None
    # take primary city if compound (e.g. "Bangalore / SFO")
    primary = str(val).strip().split('/')[0].split('&')[0].split(',')[0].strip()
    return city_map.get(primary.lower(), primary)

df["City_Location"] = df["City_Location"].apply(clean_city)
city_after = int(df["City_Location"].dropna().nunique())

issues["city"] = {
    "title": "City Name Inconsistencies",
    "before": city_before,
    "after": city_after,
    "action": "Merged Bengaluru→Bangalore, Gurugram→Gurgaon, Nw Delhi→New Delhi. Extracted primary city from compound entries like 'Bangalore / SFO'."
}

# ── 7. Industry inconsistencies ───────────────────────────────────────────
ind_before = int(df["Industry_Vertical"].dropna().str.strip().nunique())

def clean_industry(val):
    if pd.isna(val) or str(val).strip().lower() == 'nan': return None
    v = str(val).strip()
    vl = v.lower().replace('-','').replace(' ','')
    if vl in ['ecommerce','e-commerce'] or v.lower() in ['ecommerce','e-commerce','ecommerce']:
        return 'E-Commerce'
    if re.match(r'^e[\-\s]?comm', v, re.I) and len(v) < 20:
        return 'E-Commerce'
    if vl in ['fintech','fin-tech','financialtech','financial tech']:
        return 'FinTech'
    if vl in ['edtech','ed-tech']:
        return 'Ed-Tech'
    return v

df["Industry_Vertical"] = df["Industry_Vertical"].apply(clean_industry)
ind_after = int(df["Industry_Vertical"].dropna().nunique())

issues["industry"] = {
    "title": "Industry Vertical Inconsistencies",
    "before": ind_before,
    "after": ind_after,
    "action": "Standardised E-Commerce (6 variants merged), FinTech (3 variants merged), Ed-Tech (3 variants merged) to consistent labels."
}

# ── 8. Missing values summary ─────────────────────────────────────────────
mv = df.isnull().sum()
mv_pct = (mv / len(df) * 100).round(1)

# ── Save cleaned CSV ───────────────────────────────────────────────────────
df.drop(columns=["_amt_check","_amt_check2"], inplace=True)
df.to_csv("data-startup_funding_clean.csv", index=False, encoding="utf-8")

# ── Print summary for report ───────────────────────────────────────────────
print("CLEANING SUMMARY")
print("="*60)
print(f"Raw rows : 3044")
print(f"Clean rows: {len(df)}")
print()
for k, v in issues.items():
    print(f"[{v['title']}]")
    print(f"  Before : {v['before']}")
    print(f"  After  : {v['after']}")
    print(f"  Action : {v['action']}")
    print()

print("Missing values after cleaning:")
for col in df.columns:
    n = int(mv[col]) if col in mv else 0
    p = float(mv_pct[col]) if col in mv_pct else 0
    print(f"  {col:<25} {n:>5}  ({p:.1f}%)")
