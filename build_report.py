import base64
import os

charts = {
    "industries": "charts/01_top_industries.png",
    "cities":     "charts/02_top_cities.png",
    "inv_types":  "charts/03_investment_types.png",
    "startups":   "charts/04_top_startups.png",
    "monthly":    "charts/05_monthly_trend.png",
    "yearly":     "charts/06_yearly_funding.png",
    # Correlation charts
    "c_heatmap":    "charts/corr/c1_heatmap.png",
    "c_amt_year":   "charts/corr/c2_amount_vs_year.png",
    "c_amt_inv":    "charts/corr/c3_amount_vs_invtype.png",
    "c_amt_city":   "charts/corr/c4_amount_vs_city.png",
    "c_amt_ind":    "charts/corr/c5_amount_vs_industry.png",
    "c_city_inv":   "charts/corr/c6_city_vs_invtype.png",
    "c_ind_trend":  "charts/corr/c7_industry_trend.png",
    # Distribution charts
    "d_amount":   "charts/dist/d1_amount_dist.png",
    "d_year":     "charts/dist/d2_year_dist.png",
    "d_month":    "charts/dist/d3_month_dist.png",
    "d_invtype":  "charts/dist/d4_invtype_dist.png",
    "d_city":     "charts/dist/d5_city_dist.png",
    "d_industry": "charts/dist/d6_industry_dist.png",
}

b64 = {}
for k, path in charts.items():
    with open(path, "rb") as f:
        b64[k] = base64.b64encode(f.read()).decode()

html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Startup Funding Analysis</title>
<style>
  *{{box-sizing:border-box;margin:0;padding:0}}
  body{{font-family:-apple-system,"Segoe UI",system-ui,sans-serif;background:#f7f8fa;color:#1f2328;font-size:15px;line-height:1.6}}
  header{{background:#1f2328;color:#fff;padding:28px 40px}}
  header h1{{font-size:24px;font-weight:700;margin-bottom:4px}}
  header p{{font-size:13px;color:#9ba3ad}}
  /* Three-column page layout */
  .page-wrap{{display:flex;align-items:flex-start;max-width:1500px;margin:0 auto;padding:32px 24px;gap:24px}}
  .container{{flex:1;min-width:0;order:2}}
  /* Left nav panel */
  .nav-panel{{width:200px;flex-shrink:0;position:sticky;top:24px;background:#fff;border:1px solid #e5e7eb;border-radius:10px;overflow:hidden;max-height:calc(100vh - 48px);overflow-y:auto;order:1}}
  .nav-panel-header{{background:#1f2328;padding:12px 14px;font-size:11px;font-weight:700;color:#9ba3ad;text-transform:uppercase;letter-spacing:.07em}}
  .nav-list{{list-style:none;padding:8px 0;margin:0}}
  .nav-list li a{{display:flex;align-items:center;gap:8px;padding:8px 14px;font-size:12px;color:#57606a;text-decoration:none;border-left:3px solid transparent;transition:background .15s}}
  .nav-list li a:hover{{background:#f7f8fa;color:#1f2328}}
  .nav-list li a.active{{border-left-color:#3b82d4;background:#eff6ff;color:#1d4ed8;font-weight:600}}
  .nav-dot{{width:8px;height:8px;border-radius:50%;flex-shrink:0}}
  /* Right panel — student details */
  .student-panel{{width:200px;flex-shrink:0;position:sticky;top:24px;background:#fff;border:1px solid #e5e7eb;border-radius:10px;overflow:hidden;order:3}}
  .student-panel-header{{background:#1f2328;padding:16px;text-align:center}}
  .student-avatar{{width:56px;height:56px;border-radius:50%;background:#3b82d4;margin:0 auto 10px;display:flex;align-items:center;justify-content:center;font-size:20px;font-weight:700;color:#fff;letter-spacing:1px}}
  .student-panel-header h3{{font-size:13px;font-weight:700;color:#fff;margin-bottom:2px}}
  .student-panel-header p{{font-size:11px;color:#9ba3ad}}
  .student-panel-body{{padding:12px}}
  .student-row{{display:flex;flex-direction:column;padding:7px 0;border-bottom:1px solid #f0f1f3}}
  .student-row:last-child{{border-bottom:none}}
  .student-label{{font-size:10px;text-transform:uppercase;letter-spacing:.06em;color:#57606a;margin-bottom:2px}}
  .student-value{{font-size:12px;font-weight:600;color:#1f2328}}
  .student-panel-footer{{background:#f7f8fa;padding:8px 12px;text-align:center;font-size:11px;color:#57606a;border-top:1px solid #e5e7eb}}
  @media(max-width:1000px){{.page-wrap{{flex-direction:column}}.nav-panel,.student-panel{{width:100%;position:static;max-height:none}}}}
  h2{{font-size:17px;font-weight:700;margin:36px 0 16px;color:#1f2328;border-left:4px solid #3b82d4;padding-left:12px}}
  .kpi-grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr));gap:16px;margin-bottom:32px}}
  .kpi{{background:#fff;border:1px solid #e5e7eb;border-radius:8px;padding:20px 20px 16px}}
  .kpi .label{{font-size:11px;text-transform:uppercase;letter-spacing:.06em;color:#57606a;margin-bottom:6px}}
  .kpi .value{{font-size:22px;font-weight:700;color:#1f2328}}
  .kpi .sub{{font-size:11px;color:#57606a;margin-top:4px}}
  .charts-grid{{display:grid;grid-template-columns:1fr 1fr;gap:24px}}
  .chart-card{{background:#fff;border:1px solid #e5e7eb;border-radius:8px;padding:20px}}
  .chart-card.wide{{grid-column:1/-1}}
  .chart-card h3{{font-size:13px;font-weight:600;color:#57606a;text-transform:uppercase;letter-spacing:.05em;margin-bottom:14px}}
  .chart-card img{{width:100%;height:auto;display:block;border-radius:4px}}
  table{{width:100%;border-collapse:collapse;background:#fff;border:1px solid #e5e7eb;border-radius:8px;overflow:hidden}}
  th{{background:#f7f8fa;font-size:12px;text-transform:uppercase;letter-spacing:.05em;color:#57606a;padding:10px 16px;text-align:left;border-bottom:1px solid #e5e7eb}}
  td{{padding:10px 16px;border-bottom:1px solid #f0f1f3;font-size:14px}}
  tr:last-child td{{border-bottom:none}}
  tr:hover td{{background:#fafbfc}}
  .badge{{display:inline-block;padding:2px 8px;border-radius:12px;font-size:11px;font-weight:600}}
  .badge-blue{{background:#dbeafe;color:#1d4ed8}}
  .badge-green{{background:#dcfce7;color:#15803d}}
  footer{{text-align:center;padding:24px;font-size:12px;color:#57606a;border-top:1px solid #e5e7eb;margin-top:48px}}
  @media(max-width:700px){{.charts-grid{{grid-template-columns:1fr}}.chart-card.wide{{grid-column:1}}}}
  /* About Data section */
  .about-box{{background:#fff;border:1px solid #e5e7eb;border-radius:8px;padding:24px;margin-bottom:28px}}
  .about-box h3{{font-size:16px;font-weight:700;color:#1f2328;margin-bottom:6px}}
  .about-box p{{font-size:14px;color:#57606a;line-height:1.7;margin-bottom:18px}}
  .about-meta{{display:flex;flex-wrap:wrap;gap:10px;margin-bottom:20px}}
  .meta-tag{{background:#f7f8fa;border:1px solid #e5e7eb;border-radius:6px;padding:5px 12px;font-size:12px;color:#1f2328}}
  .meta-tag span{{font-weight:600;color:#3b82d4}}
  /* Scrollable preview table */
  .preview-wrap{{border:1px solid #e5e7eb;border-radius:8px;overflow:hidden}}
  .preview-wrap table{{width:100%;border-collapse:collapse;min-width:900px}}
  .preview-scroll{{overflow-x:auto;overflow-y:auto;max-height:calc(7 * 44px + 44px)}}
  .preview-wrap thead th{{font-size:11px;text-transform:uppercase;letter-spacing:.05em;padding:11px 14px;text-align:left;position:sticky;top:0;z-index:2;white-space:nowrap;border-bottom:none;color:#fff;cursor:default}}
  .preview-wrap tbody td{{padding:10px 14px;border-bottom:1px solid #f0f1f3;font-size:13px;white-space:nowrap;max-width:200px;overflow:hidden;text-overflow:ellipsis}}
  .preview-wrap tbody tr:nth-child(odd) td{{background:#fafbfc}}
  .preview-wrap tbody tr:hover td{{background:#eff6ff}}
  .preview-label{{font-size:12px;color:#57606a;margin-bottom:8px;font-style:italic}}
  /* Column type header colours */
  th.col-unique{{background:#7c5cd8}}
  th.col-date{{background:#d97706}}
  th.col-num{{background:#1d6fbd}}
  th.col-cat{{background:#15803d}}
  /* Legend */
  .col-legend{{display:flex;flex-wrap:wrap;gap:10px;margin-top:12px}}
  .col-legend-item{{display:flex;align-items:center;gap:6px;font-size:12px;color:#1f2328}}
  .col-legend-dot{{width:12px;height:12px;border-radius:3px;flex-shrink:0}}
  .dot-unique{{background:#7c5cd8}}
  .dot-date{{background:#d97706}}
  .dot-num{{background:#1d6fbd}}
  .dot-cat{{background:#15803d}}
  /* Column descriptions */
  .col-desc-grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:10px;margin-top:20px}}
  .col-desc-item{{display:flex;align-items:flex-start;gap:10px;background:#f7f8fa;border:1px solid #e5e7eb;border-radius:6px;padding:10px 12px}}
  .col-desc-badge{{flex-shrink:0;width:10px;height:10px;border-radius:2px;margin-top:4px}}
  .col-desc-name{{font-size:12px;font-weight:600;color:#1f2328;margin-bottom:2px}}
  .col-desc-text{{font-size:12px;color:#57606a;line-height:1.5}}
  /* Data Cleaning section */
  .cleaning-grid{{display:grid;grid-template-columns:1fr 1fr;gap:20px;margin-bottom:24px}}
  .cleaning-card{{background:#fff;border:1px solid #e5e7eb;border-radius:8px;padding:20px}}
  .cleaning-card h4{{font-size:13px;font-weight:700;color:#1f2328;margin-bottom:14px;display:flex;align-items:center;gap:8px}}
  .cleaning-card h4 .icon{{width:20px;height:20px;border-radius:4px;display:inline-flex;align-items:center;justify-content:center;font-size:11px;font-weight:700;color:#fff;flex-shrink:0}}
  .mv-table{{width:100%;border-collapse:collapse}}
  .mv-table th{{font-size:11px;text-transform:uppercase;letter-spacing:.04em;color:#57606a;padding:4px 8px;text-align:left;border-bottom:1px solid #e5e7eb}}
  .mv-table td{{font-size:12px;padding:5px 8px;border-bottom:1px solid #f0f1f3;color:#1f2328}}
  .mv-table tr:last-child td{{border-bottom:none}}
  .mv-bar-wrap{{background:#f0f1f3;border-radius:3px;height:6px;width:100%;overflow:hidden}}
  .mv-bar{{height:6px;border-radius:3px}}
  .cleaning-step{{display:flex;align-items:flex-start;gap:10px;padding:8px 0;border-bottom:1px solid #f0f1f3}}
  .cleaning-step:last-child{{border-bottom:none}}
  .step-num{{width:20px;height:20px;border-radius:50%;background:#3b82d4;color:#fff;font-size:11px;font-weight:700;display:flex;align-items:center;justify-content:center;flex-shrink:0;margin-top:1px}}
  .step-title{{font-size:13px;font-weight:600;color:#1f2328;margin-bottom:2px}}
  .step-desc{{font-size:12px;color:#57606a;line-height:1.5}}
  .step-tag{{display:inline-block;padding:1px 7px;border-radius:10px;font-size:10px;font-weight:600;margin-left:6px;vertical-align:middle}}
  .tag-fixed{{background:#dcfce7;color:#15803d}}
  .tag-kept{{background:#fef9c3;color:#854d0e}}
  .tag-removed{{background:#fee2e2;color:#b91c1c}}
  .summary-row{{display:flex;gap:16px;flex-wrap:wrap;margin-top:4px}}
  .summary-pill{{background:#f7f8fa;border:1px solid #e5e7eb;border-radius:6px;padding:5px 12px;font-size:12px;color:#1f2328}}
  .summary-pill b{{color:#3b82d4}}
  @media(max-width:700px){{.cleaning-grid{{grid-template-columns:1fr}}}}
</style>
</head>
<body>
<header>
  <h1>Indian Startup Funding Analysis</h1>
  <p>Dataset: 3,043 funding deals &nbsp;|&nbsp; Cleaned &amp; analysed with Python + Matplotlib &nbsp;|&nbsp; December 2026</p>
</header>
<div class="page-wrap">

<!-- ── LEFT NAV PANEL ── -->
<nav class="nav-panel">
  <div class="nav-panel-header">Contents</div>
  <ul class="nav-list">
    <li><a href="#about"><span class="nav-dot" style="background:#3b82d4"></span>About Data</a></li>
    <li><a href="#cleaning"><span class="nav-dot" style="background:#e55"></span>Data Cleaning</a></li>
    <li><a href="#distribution"><span class="nav-dot" style="background:#7c5cd8"></span>Distribution</a></li>
    <li><a href="#correlation"><span class="nav-dot" style="background:#15803d"></span>Correlation</a></li>
    <li><a href="#kpis"><span class="nav-dot" style="background:#3b82d4"></span>KPIs</a></li>
    <li><a href="#metrics"><span class="nav-dot" style="background:#d97706"></span>Key Metrics</a></li>
    <li><a href="#charts"><span class="nav-dot" style="background:#0e7490"></span>Charts</a></li>
    <li><a href="#industries"><span class="nav-dot" style="background:#be185d"></span>Industries</a></li>
    <li><a href="#cities"><span class="nav-dot" style="background:#1d6fbd"></span>Cities</a></li>
    <li><a href="#startups"><span class="nav-dot" style="background:#d97706"></span>Top Startups</a></li>
    <li><a href="#stats"><span class="nav-dot" style="background:#57606a"></span>Statistics</a></li>
    <li><a href="#ai-assist"><span class="nav-dot" style="background:#3b82d4"></span>AI Assist</a></li>
  </ul>
</nav>

<!-- ── RIGHT PANEL ── -->
<aside class="student-panel">

  <!-- Student details -->
  <div class="student-panel-header">
    <div class="student-avatar">KA</div>
    <h3>Kenneth Aldrien Lobo</h3>
    <p>Data Analysis Project</p>
  </div>
  <div class="student-panel-body">
    <div class="student-row">
      <span class="student-label">Roll No.</span>
      <span class="student-value">26250147</span>
    </div>
    <div class="student-row">
      <span class="student-label">Branch</span>
      <span class="student-value">MCA</span>
    </div>
    <div class="student-row">
      <span class="student-label">Year</span>
      <span class="student-value">1st Year</span>
    </div>
    <div class="student-row">
      <span class="student-label">College</span>
      <span class="student-value">St. Aloysious</span>
    </div>
    <div class="student-row">
      <span class="student-label">Date</span>
      <span class="student-value">19 / 12 / 2026</span>
    </div>
  </div>

  <!-- Project details -->
  <div style="background:#f7f8fa;padding:10px 14px;font-size:10px;font-weight:700;color:#9ba3ad;text-transform:uppercase;letter-spacing:.07em;border-top:2px solid #e5e7eb;border-bottom:1px solid #e5e7eb">Project Details</div>
  <div class="student-panel-body">
    <div class="student-row">
      <span class="student-label">Title</span>
      <span class="student-value" style="line-height:1.4">Online Retail Store Sales Data Analysis</span>
    </div>
    <div class="student-row">
      <span class="student-label">Description</span>
      <span class="student-value" style="font-weight:400;font-size:11px;color:#57606a;line-height:1.5">Analysis of Indian startup funding deals covering deal counts, funding amounts, top investors, cities, industries and investment trends from 2015 to 2020.</span>
    </div>
    <div class="student-row">
      <span class="student-label">Data Source</span>
      <span class="student-value">Kaggle</span>
    </div>
    <div class="student-row" style="border-bottom:none">
      <span class="student-label">Data Source Link</span>
      <a href="https://www.kaggle.com/datasets/sudalairajkumar/indian-startup-funding" target="_blank"
         style="font-size:11px;color:#3b82d4;word-break:break-all;text-decoration:none;font-weight:500">kaggle.com/datasets&#8203;/indian-startup-funding</a>
    </div>
  </div>

  <div class="student-panel-footer">Indian Startup Funding Dataset</div>
</aside>

<!-- ── MAIN CONTENT ── -->
<div class="container">

  <h2 id="about">About Data</h2>
  <div class="about-box">
    <h3>Indian Startup Funding Dataset</h3>
    <p>
      This dataset captures startup funding activity across India, tracking investment deals from 2015 to 2020.
      It includes details on the startup name, industry sector, city of operation, investors involved,
      type of investment round, and the amount raised in USD. The data provides a comprehensive view of
      the Indian startup ecosystem — from early-stage seed rounds to large private equity deals — covering
      over 3,000 transactions across technology, e-commerce, healthcare, fintech, and many more sectors.
    </p>
    <div class="about-meta">
      <div class="meta-tag">Total Rows <span>3,044</span></div>
      <div class="meta-tag">Columns <span>10</span></div>
      <div class="meta-tag">Date Range <span>2015 – 2020</span></div>
      <div class="meta-tag">Geography <span>India</span></div>
      <div class="meta-tag">Currency <span>USD</span></div>
      <div class="meta-tag">Missing Amounts <span>979 rows</span></div>
    </div>
    <p class="preview-label">Data preview — first 7 rows fixed, scroll to see more</p>
    <div class="preview-wrap">
      <div class="preview-scroll">
        <table>
          <thead>
            <tr>
              <th class="col-unique">#</th>
              <th class="col-date">Date</th>
              <th class="col-cat">Startup Name</th>
              <th class="col-cat">Industry</th>
              <th class="col-cat">Sub-Vertical</th>
              <th class="col-cat">City</th>
              <th class="col-cat">Investors</th>
              <th class="col-cat">Investment Type</th>
              <th class="col-num">Amount (USD)</th>
            </tr>
          </thead>
          <tbody>
            <tr><td>1</td><td>09/01/2020</td><td>BYJU'S</td><td>E-Tech</td><td>E-learning</td><td>Bengaluru</td><td>Tiger Global Management</td><td>Private Equity Round</td><td>20,00,00,000</td></tr>
            <tr><td>2</td><td>13/01/2020</td><td>Shuttl</td><td>Transportation</td><td>App based shuttle service</td><td>Gurgaon</td><td>Susquehanna Growth Equity</td><td>Series C</td><td>80,48,394</td></tr>
            <tr><td>3</td><td>09/01/2020</td><td>Mamaearth</td><td>E-commerce</td><td>Retailer of baby products</td><td>Bengaluru</td><td>Sequoia Capital India</td><td>Series B</td><td>1,83,58,860</td></tr>
            <tr><td>4</td><td>02/01/2020</td><td>WealthBucket</td><td>FinTech</td><td>Online Investment</td><td>New Delhi</td><td>Vinod Khatumal</td><td>Pre-series A</td><td>30,00,000</td></tr>
            <tr><td>5</td><td>02/01/2020</td><td>Fashor</td><td>Fashion &amp; Apparel</td><td>Embroidered Clothes For Women</td><td>Mumbai</td><td>Sprout Venture Partners</td><td>Seed Round</td><td>18,00,000</td></tr>
            <tr><td>6</td><td>13/01/2020</td><td>Pando</td><td>Logistics</td><td>Freight management platform</td><td>Chennai</td><td>Chiratae Ventures</td><td>Series A</td><td>90,00,000</td></tr>
            <tr><td>7</td><td>10/01/2020</td><td>Zomato</td><td>Hospitality</td><td>Online Food Delivery</td><td>Gurgaon</td><td>Ant Financial</td><td>Private Equity Round</td><td>15,00,00,000</td></tr>
            <tr><td>8</td><td>12/12/2019</td><td>Ecozen</td><td>Technology</td><td>Agritech</td><td>Pune</td><td>Sathguru Catalyzer Advisors</td><td>Series A</td><td>60,00,000</td></tr>
            <tr><td>9</td><td>06/12/2019</td><td>CarDekho</td><td>E-Commerce</td><td>Automobile</td><td>Gurgaon</td><td>Ping An Global Voyager Fund</td><td>Series D</td><td>7,00,00,000</td></tr>
            <tr><td>10</td><td>03/12/2019</td><td>Dhruva Space</td><td>Aerospace</td><td>Satellite Communication</td><td>Bengaluru</td><td>Mumbai Angels</td><td>Seed</td><td>5,00,00,000</td></tr>
            <tr><td>11</td><td>13/12/2019</td><td>Rivigo</td><td>Technology</td><td>Logistics Services</td><td>Gurgaon</td><td>SAIF Partners</td><td>Series F</td><td>2,00,00,000</td></tr>
            <tr><td>12</td><td>17/12/2019</td><td>Healthians</td><td>Healthcare</td><td>Food Solutions Corporate</td><td>Bengaluru</td><td>Paytm, NPTK, Sabre Partners</td><td>Series C</td><td>1,20,00,000</td></tr>
            <tr><td>13</td><td>16/12/2019</td><td>Licious</td><td>E-Commerce</td><td>Online Meat &amp; Seafood</td><td>Bengaluru</td><td>Vertex Growth Fund</td><td>Series E</td><td>3,00,00,000</td></tr>
            <tr><td>14</td><td>16/12/2019</td><td>InCred</td><td>Finance</td><td>Non-Banking Financial Co.</td><td>Mumbai</td><td>—</td><td>Debt Funding</td><td>59,00,000</td></tr>
            <tr><td>15</td><td>14/12/2019</td><td>Trell</td><td>Video</td><td>Experience Discovery Platform</td><td>Bengaluru</td><td>Ruizheng Investment</td><td>Seed Round</td><td>20,00,000</td></tr>
            <tr><td>16</td><td>11/12/2019</td><td>Rein Games</td><td>Gaming</td><td>Real money gaming</td><td>Noida</td><td>Manipal Education (MEMG)</td><td>Seed Round</td><td>5,00,00,000</td></tr>
            <tr><td>17</td><td>20/12/2019</td><td>Lenskart.com</td><td>E-Commerce</td><td>Online Eyewear</td><td>Faridabad</td><td>SoftBank Vision Fund</td><td>Series G</td><td>23,10,00,000</td></tr>
            <tr><td>18</td><td>13/11/2019</td><td>Freshworks</td><td>Software</td><td>Business engagement tools</td><td>San Francisco</td><td>Sequoia, CapitalG, Accel</td><td>Series H</td><td>15,00,00,000</td></tr>
            <tr><td>19</td><td>14/11/2019</td><td>Misters</td><td>Health &amp; Wellness</td><td>Men's Health brand</td><td>Gurgaon</td><td>Sauce.vc, Rainforest Ventures</td><td>Series B</td><td>4,86,000</td></tr>
            <tr><td>20</td><td>13/11/2019</td><td>Sunstone Eduversity</td><td>Education</td><td>E-learning</td><td>Gurgaon</td><td>Prime Venture Partners</td><td>Seed</td><td>15,00,000</td></tr>
          </tbody>
        </table>
      </div>
    </div>
    <div class="col-legend">
      <div class="col-legend-item"><div class="col-legend-dot dot-unique"></div> Unique / ID column</div>
      <div class="col-legend-item"><div class="col-legend-dot dot-date"></div> Date column</div>
      <div class="col-legend-item"><div class="col-legend-dot dot-num"></div> Numerical column</div>
      <div class="col-legend-item"><div class="col-legend-dot dot-cat"></div> Categorical column</div>
    </div>
    <div class="col-desc-grid">
      <div class="col-desc-item"><div class="col-desc-badge" style="background:#7c5cd8"></div><div><div class="col-desc-name">Sr No</div><div class="col-desc-text">Sequential row identifier — unique for every funding record.</div></div></div>
      <div class="col-desc-item"><div class="col-desc-badge" style="background:#d97706"></div><div><div class="col-desc-name">Date</div><div class="col-desc-text">Date the funding deal was announced or reported (DD/MM/YYYY).</div></div></div>
      <div class="col-desc-item"><div class="col-desc-badge" style="background:#15803d"></div><div><div class="col-desc-name">Startup Name</div><div class="col-desc-text">Name of the startup company that received the funding.</div></div></div>
      <div class="col-desc-item"><div class="col-desc-badge" style="background:#15803d"></div><div><div class="col-desc-name">Industry Vertical</div><div class="col-desc-text">Broad industry sector the startup operates in (e.g. FinTech, E-Commerce).</div></div></div>
      <div class="col-desc-item"><div class="col-desc-badge" style="background:#15803d"></div><div><div class="col-desc-name">Sub-Vertical</div><div class="col-desc-text">More specific niche or sub-category within the industry vertical.</div></div></div>
      <div class="col-desc-item"><div class="col-desc-badge" style="background:#15803d"></div><div><div class="col-desc-name">City Location</div><div class="col-desc-text">Indian city where the startup is headquartered or primarily based.</div></div></div>
      <div class="col-desc-item"><div class="col-desc-badge" style="background:#15803d"></div><div><div class="col-desc-name">Investors Name</div><div class="col-desc-text">Name(s) of the investor(s) or venture capital firms who funded the startup.</div></div></div>
      <div class="col-desc-item"><div class="col-desc-badge" style="background:#15803d"></div><div><div class="col-desc-name">Investment Type</div><div class="col-desc-text">Stage or type of funding round (e.g. Seed, Series A, Private Equity).</div></div></div>
      <div class="col-desc-item"><div class="col-desc-badge" style="background:#1d6fbd"></div><div><div class="col-desc-name">Amount in USD</div><div class="col-desc-text">Total funding amount raised in US Dollars; some records have missing values.</div></div></div>
      <div class="col-desc-item"><div class="col-desc-badge" style="background:#57606a"></div><div><div class="col-desc-name">Remarks</div><div class="col-desc-text">Optional free-text notes or additional context about the deal; mostly empty.</div></div></div>
    </div>
  </div>

  <h2 id="cleaning">Data Cleaning</h2>

  <!-- Error type cards -->
  <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(320px,1fr));gap:16px;margin-bottom:20px">

    <!-- Issue 1: Encoding noise -->
    <div class="cleaning-card">
      <h4><span class="icon" style="background:#7c5cd8">ENC</span> Encoding Noise</h4>
      <div style="display:flex;gap:24px;margin-bottom:10px">
        <div><div style="font-size:11px;color:#57606a;text-transform:uppercase">Before</div><div style="font-size:22px;font-weight:700;color:#b91c1c">69</div><div style="font-size:11px;color:#57606a">cells affected</div></div>
        <div style="font-size:22px;color:#9ba3ad;align-self:center">&#8594;</div>
        <div><div style="font-size:11px;color:#57606a;text-transform:uppercase">After</div><div style="font-size:22px;font-weight:700;color:#15803d">0</div><div style="font-size:11px;color:#57606a">errors remain</div></div>
      </div>
      <div class="step-tag tag-fixed" style="margin-bottom:8px">Fixed</div>
      <div class="step-desc">Non-breaking space characters (<code>\\xc2\\xa0</code>) and latin1 escape sequences were embedded in Startup Name, City, Industry and Amount columns — all stripped and re-decoded as UTF-8.</div>
    </div>

    <!-- Issue 2: Malformed dates -->
    <div class="cleaning-card">
      <h4><span class="icon" style="background:#d97706">DATE</span> Malformed Dates</h4>
      <div style="display:flex;gap:24px;margin-bottom:10px">
        <div><div style="font-size:11px;color:#57606a;text-transform:uppercase">Before</div><div style="font-size:22px;font-weight:700;color:#b91c1c">8</div><div style="font-size:11px;color:#57606a">bad dates</div></div>
        <div style="font-size:22px;color:#9ba3ad;align-self:center">&#8594;</div>
        <div><div style="font-size:11px;color:#57606a;text-transform:uppercase">After</div><div style="font-size:22px;font-weight:700;color:#d97706">6</div><div style="font-size:11px;color:#57606a">still unparseable</div></div>
      </div>
      <div class="step-tag tag-fixed" style="margin-bottom:8px">Partially Fixed</div>
      <div class="step-desc">Fixed: missing separator <code>05/072018&#8594;05/07/2018</code>, wrong year <code>015&#8594;2015</code>, dots as separator <code>12/05.2015&#8594;12/05/2015</code>. 6 rows with encoding noise in date remain unparseable.</div>
    </div>

    <!-- Issue 3: Non-numeric amounts -->
    <div class="cleaning-card">
      <h4><span class="icon" style="background:#1d6fbd">AMT</span> Non-numeric Amounts</h4>
      <div style="display:flex;gap:24px;margin-bottom:10px">
        <div><div style="font-size:11px;color:#57606a;text-transform:uppercase">Before</div><div style="font-size:22px;font-weight:700;color:#b91c1c">18</div><div style="font-size:11px;color:#57606a">text values</div></div>
        <div style="font-size:22px;color:#9ba3ad;align-self:center">&#8594;</div>
        <div><div style="font-size:11px;color:#57606a;text-transform:uppercase">After</div><div style="font-size:22px;font-weight:700;color:#15803d">0</div><div style="font-size:11px;color:#57606a">errors remain</div></div>
      </div>
      <div class="step-tag tag-fixed" style="margin-bottom:8px">Fixed</div>
      <div class="step-desc">18 rows had text like <code>"undisclosed"</code>, <code>"unknown"</code>, or <code>"14,342,000+"</code> in the Amount column. All replaced with NaN and treated as missing — cannot be recovered.</div>
    </div>

    <!-- Issue 4: URL as startup name -->
    <div class="cleaning-card">
      <h4><span class="icon" style="background:#e55">URL</span> URL as Startup Name</h4>
      <div style="display:flex;gap:24px;margin-bottom:10px">
        <div><div style="font-size:11px;color:#57606a;text-transform:uppercase">Before</div><div style="font-size:22px;font-weight:700;color:#b91c1c">1</div><div style="font-size:11px;color:#57606a">invalid row</div></div>
        <div style="font-size:22px;color:#9ba3ad;align-self:center">&#8594;</div>
        <div><div style="font-size:11px;color:#57606a;text-transform:uppercase">After</div><div style="font-size:22px;font-weight:700;color:#15803d">0</div><div style="font-size:11px;color:#57606a">errors remain</div></div>
      </div>
      <div class="step-tag tag-removed" style="margin-bottom:8px">Removed</div>
      <div class="step-desc">1 row had <code>https://www.wealthbucket.in/</code> as the startup name — a data entry error. The entire row was dropped as it cannot be reliably corrected.</div>
    </div>

    <!-- Issue 5: Investment type inconsistencies -->
    <div class="cleaning-card">
      <h4><span class="icon" style="background:#15803d">INV</span> Investment Type Variants</h4>
      <div style="display:flex;gap:24px;margin-bottom:10px">
        <div><div style="font-size:11px;color:#57606a;text-transform:uppercase">Before</div><div style="font-size:22px;font-weight:700;color:#b91c1c">54</div><div style="font-size:11px;color:#57606a">unique values</div></div>
        <div style="font-size:22px;color:#9ba3ad;align-self:center">&#8594;</div>
        <div><div style="font-size:11px;color:#57606a;text-transform:uppercase">After</div><div style="font-size:22px;font-weight:700;color:#15803d">30</div><div style="font-size:11px;color:#57606a">unique values</div></div>
      </div>
      <div class="step-tag tag-fixed" style="margin-bottom:8px">Fixed</div>
      <div class="step-desc">25+ label variants merged into standard categories: <code>Seed Funding</code> (8 variants), <code>Private Equity</code> (4 variants), <code>Pre-Series A</code> (3 variants), <code>Debt Funding</code> (3 variants), <code>Angel Funding</code> (2 variants), <code>Crowd Funding</code> (2 variants).</div>
    </div>

    <!-- Issue 6: City inconsistencies -->
    <div class="cleaning-card">
      <h4><span class="icon" style="background:#0e7490">CITY</span> City Name Variants</h4>
      <div style="display:flex;gap:24px;margin-bottom:10px">
        <div><div style="font-size:11px;color:#57606a;text-transform:uppercase">Before</div><div style="font-size:22px;font-weight:700;color:#b91c1c">112</div><div style="font-size:11px;color:#57606a">unique values</div></div>
        <div style="font-size:22px;color:#9ba3ad;align-self:center">&#8594;</div>
        <div><div style="font-size:11px;color:#57606a;text-transform:uppercase">After</div><div style="font-size:22px;font-weight:700;color:#15803d">80</div><div style="font-size:11px;color:#57606a">unique values</div></div>
      </div>
      <div class="step-tag tag-fixed" style="margin-bottom:8px">Fixed</div>
      <div class="step-desc">Merged <code>Bengaluru&#8594;Bangalore</code> (141 rows), <code>Gurugram&#8594;Gurgaon</code> (50 rows), <code>Nw Delhi&#8594;New Delhi</code> (1 row). Extracted primary city from compound entries like <code>"Bangalore / SFO"</code>.</div>
    </div>

    <!-- Issue 7: Industry inconsistencies -->
    <div class="cleaning-card">
      <h4><span class="icon" style="background:#be185d">IND</span> Industry Vertical Variants</h4>
      <div style="display:flex;gap:24px;margin-bottom:10px">
        <div><div style="font-size:11px;color:#57606a;text-transform:uppercase">Before</div><div style="font-size:22px;font-weight:700;color:#b91c1c">821</div><div style="font-size:11px;color:#57606a">unique values</div></div>
        <div style="font-size:22px;color:#9ba3ad;align-self:center">&#8594;</div>
        <div><div style="font-size:11px;color:#57606a;text-transform:uppercase">After</div><div style="font-size:22px;font-weight:700;color:#15803d">807</div><div style="font-size:11px;color:#57606a">unique values</div></div>
      </div>
      <div class="step-tag tag-fixed" style="margin-bottom:8px">Fixed</div>
      <div class="step-desc">Standardised top inconsistencies: <code>eCommerce / ECommerce / E-commerce / Ecommerce</code> (6 variants &#8594; <code>E-Commerce</code>), <code>Fin-Tech / Financial Tech / Fintech</code> (3 variants &#8594; <code>FinTech</code>), <code>EdTech / Ed-tech / Edtech</code> (3 variants &#8594; <code>Ed-Tech</code>).</div>
    </div>

    <!-- Issue 8: Duplicates check -->
    <div class="cleaning-card">
      <h4><span class="icon" style="background:#15803d">DUP</span> Duplicate Rows</h4>
      <div style="display:flex;gap:24px;margin-bottom:10px">
        <div><div style="font-size:11px;color:#57606a;text-transform:uppercase">Before</div><div style="font-size:22px;font-weight:700;color:#15803d">0</div><div style="font-size:11px;color:#57606a">duplicates</div></div>
        <div style="font-size:22px;color:#9ba3ad;align-self:center">&#8594;</div>
        <div><div style="font-size:11px;color:#57606a;text-transform:uppercase">After</div><div style="font-size:22px;font-weight:700;color:#15803d">0</div><div style="font-size:11px;color:#57606a">duplicates</div></div>
      </div>
      <div class="step-tag tag-fixed" style="margin-bottom:8px">No Action Needed</div>
      <div class="step-desc">Checked all 3,044 rows for exact duplicates — none found. The dataset has no repeated funding records.</div>
    </div>

  </div>

  <!-- Missing values table -->
  <div class="cleaning-card" style="margin-bottom:20px">
    <h4><span class="icon" style="background:#e55">!</span> Missing Values per Column (after cleaning)</h4>
    <table class="mv-table">
      <thead><tr><th>Column</th><th>Type</th><th>Missing</th><th>%</th><th style="min-width:120px">Bar</th></tr></thead>
      <tbody>
        <tr><td>Sr No</td><td>Unique/ID</td><td>0</td><td>0.0%</td><td><div class="mv-bar-wrap"><div class="mv-bar" style="width:0%;background:#15803d"></div></div></td></tr>
        <tr><td>Date</td><td>Date</td><td>0</td><td>0.0%</td><td><div class="mv-bar-wrap"><div class="mv-bar" style="width:0%;background:#15803d"></div></div></td></tr>
        <tr><td>Startup Name</td><td>Categorical</td><td>0</td><td>0.0%</td><td><div class="mv-bar-wrap"><div class="mv-bar" style="width:0%;background:#15803d"></div></div></td></tr>
        <tr><td>Industry Vertical</td><td>Categorical</td><td>171</td><td>5.6%</td><td><div class="mv-bar-wrap"><div class="mv-bar" style="width:5.6%;background:#d97706"></div></div></td></tr>
        <tr><td>Sub-Vertical</td><td>Categorical</td><td>936</td><td>30.8%</td><td><div class="mv-bar-wrap"><div class="mv-bar" style="width:30.8%;background:#e55"></div></div></td></tr>
        <tr><td>City Location</td><td>Categorical</td><td>180</td><td>5.9%</td><td><div class="mv-bar-wrap"><div class="mv-bar" style="width:5.9%;background:#d97706"></div></div></td></tr>
        <tr><td>Investors Name</td><td>Categorical</td><td>24</td><td>0.8%</td><td><div class="mv-bar-wrap"><div class="mv-bar" style="width:0.8%;background:#d97706"></div></div></td></tr>
        <tr><td>Investment Type</td><td>Categorical</td><td>4</td><td>0.1%</td><td><div class="mv-bar-wrap"><div class="mv-bar" style="width:0.1%;background:#15803d"></div></div></td></tr>
        <tr><td>Amount in USD</td><td>Numerical</td><td>978</td><td>32.1%</td><td><div class="mv-bar-wrap"><div class="mv-bar" style="width:32.1%;background:#e55"></div></div></td></tr>
        <tr><td>Remarks</td><td>Text/Other</td><td>2,624</td><td>86.2%</td><td><div class="mv-bar-wrap"><div class="mv-bar" style="width:86.2%;background:#b91c1c"></div></div></td></tr>
      </tbody>
    </table>
  </div>

  <!-- Post-clean summary -->
  <div style="background:#fff;border:1px solid #e5e7eb;border-radius:8px;padding:16px 20px;margin-bottom:8px">
    <div style="font-size:13px;font-weight:600;color:#1f2328;margin-bottom:10px">Post-Cleaning Summary</div>
    <div class="summary-row">
      <div class="summary-pill">Raw rows <b>3,044</b></div>
      <div class="summary-pill">After cleaning <b>3,043</b></div>
      <div class="summary-pill">Rows removed <b>1</b></div>
      <div class="summary-pill">Errors fixed <b>125+</b></div>
      <div class="summary-pill">Inv. type variants reduced <b>54 &#8594; 30</b></div>
      <div class="summary-pill">City variants reduced <b>112 &#8594; 80</b></div>
      <div class="summary-pill">Duplicate rows <b>0</b></div>
    </div>
  </div>

  <h2 id="distribution">Data Distribution</h2>

  <!-- intro note -->
  <div style="background:#fff;border:1px solid #e5e7eb;border-radius:8px;padding:14px 18px;margin-bottom:20px;font-size:13px;color:#57606a;line-height:1.7">
    Each chart pair shows a <strong>Histogram</strong> (how values spread across ranges) and a <strong>Box Plot</strong>
    (median, quartiles, and outliers). Numerical columns use a <em>log10 scale</em> because funding amounts span
    several orders of magnitude — this makes patterns visible that would otherwise be crushed by extreme outliers.
    Categorical columns show deal-count bars on the left and funding-amount spread per category on the right.
  </div>

  <!-- Distribution chart grid: each row = one column -->
  <div style="display:flex;flex-direction:column;gap:24px;margin-bottom:8px">

    <!-- Amount in USD -->
    <div class="cleaning-card">
      <h4 style="margin-bottom:4px"><span class="icon" style="background:#1d6fbd">NUM</span> Amount in USD</h4>
      <p style="font-size:12px;color:#57606a;margin-bottom:12px">
        Right-skewed distribution — most deals are small (median $1.7M) but a few mega-deals pull the mean to $18.4M.
        On a log10 scale the histogram approximates a bell curve, confirming log-normal behaviour typical of funding data.
        Box plot shows many high-value outliers above the upper whisker.
      </p>
      <img src="data:image/png;base64,{b64['d_amount']}" alt="Amount Distribution" style="width:100%;border-radius:4px">
    </div>

    <!-- Year -->
    <div class="cleaning-card">
      <h4 style="margin-bottom:4px"><span class="icon" style="background:#d97706">DATE</span> Year</h4>
      <p style="font-size:12px;color:#57606a;margin-bottom:12px">
        Deal volume grew steadily from 2015 to a peak in 2018, then declined slightly in 2019–2020.
        The box plot shows the median year falls around 2017–2018 with a compact IQR, confirming most data
        is concentrated in the 2016–2019 period.
      </p>
      <img src="data:image/png;base64,{b64['d_year']}" alt="Year Distribution" style="width:100%;border-radius:4px">
    </div>

    <!-- Month -->
    <div class="cleaning-card">
      <h4 style="margin-bottom:4px"><span class="icon" style="background:#d97706">DATE</span> Month</h4>
      <p style="font-size:12px;color:#57606a;margin-bottom:12px">
        Deals are fairly spread across the year with a slight dip in December and a peak around January–March.
        The box plot is nearly uniform (IQR spans most months), indicating no strong seasonal concentration.
      </p>
      <img src="data:image/png;base64,{b64['d_month']}" alt="Month Distribution" style="width:100%;border-radius:4px">
    </div>

    <!-- Investment Type -->
    <div class="cleaning-card">
      <h4 style="margin-bottom:4px"><span class="icon" style="background:#15803d">CAT</span> Investment Type</h4>
      <p style="font-size:12px;color:#57606a;margin-bottom:12px">
        Heavily dominated by <strong>Seed Funding</strong> and <strong>Private Equity</strong> (each ~1,350 deals).
        The box plots reveal that Private Equity deals have a significantly higher median amount than Seed Funding —
        confirming that later-stage rounds bring in larger cheques.
      </p>
      <img src="data:image/png;base64,{b64['d_invtype']}" alt="Investment Type Distribution" style="width:100%;border-radius:4px">
    </div>

    <!-- City -->
    <div class="cleaning-card">
      <h4 style="margin-bottom:4px"><span class="icon" style="background:#0e7490">CAT</span> City Location</h4>
      <p style="font-size:12px;color:#57606a;margin-bottom:12px">
        <strong>Bangalore</strong> leads with 700 deals, followed by Mumbai (567) and New Delhi (420).
        The funding amount box plots show Mumbai and Bangalore tend to attract larger deals, while Noida and
        Gurgaon have more compressed and lower-value distributions.
      </p>
      <img src="data:image/png;base64,{b64['d_city']}" alt="City Distribution" style="width:100%;border-radius:4px">
    </div>

    <!-- Industry -->
    <div class="cleaning-card">
      <h4 style="margin-bottom:4px"><span class="icon" style="background:#be185d">CAT</span> Industry Vertical</h4>
      <p style="font-size:12px;color:#57606a;margin-bottom:12px">
        <strong>Consumer Internet</strong> dominates with 942 deals. The funding amount box plots show
        <strong>Technology</strong> and <strong>E-Commerce</strong> industries attract higher-value deals on average,
        while Healthcare and Finance show wider spread — indicating both small and large deals coexist in those sectors.
      </p>
      <img src="data:image/png;base64,{b64['d_industry']}" alt="Industry Distribution" style="width:100%;border-radius:4px">
    </div>

  </div>

  <h2 id="correlation">Data Correlation</h2>

  <!-- intro note -->
  <div style="background:#fff;border:1px solid #e5e7eb;border-radius:8px;padding:14px 18px;margin-bottom:20px;font-size:13px;color:#57606a;line-height:1.7">
    This section explores <strong>how columns relate to each other</strong>. For numerical columns, we use a
    <em>correlation heatmap</em> and <em>scatter plots</em>. For categorical vs numerical, we use
    <em>grouped box plots</em> (how does funding amount change across categories?).
    For two categorical columns, we use <em>stacked bar charts</em> (how do groups overlap?).
    All correlation values range from <strong>-1</strong> (perfect inverse) to <strong>+1</strong> (perfect positive).
  </div>

  <div style="display:flex;flex-direction:column;gap:24px;margin-bottom:8px">

    <!-- C1: Numerical heatmap -->
    <div class="cleaning-card">
      <h4 style="margin-bottom:4px"><span class="icon" style="background:#1d6fbd">r</span> Numerical Correlation Heatmap</h4>
      <p style="font-size:12px;color:#57606a;margin-bottom:12px">
        Pearson correlation between the three numerical columns: <strong>log(Amount)</strong>, <strong>Year</strong>, and <strong>Month</strong>.
        A value near <strong>0</strong> means no linear relationship; near <strong>±1</strong> means strong relationship.
        Amount vs Year shows a slight positive trend — deals got slightly larger over time.
        Month has near-zero correlation with both, confirming no seasonal effect on deal size.
      </p>
      <img src="data:image/png;base64,{b64['c_heatmap']}" alt="Correlation Heatmap" style="width:60%;display:block;margin:0 auto;border-radius:4px">
    </div>

    <!-- C2: Amount vs Year scatter -->
    <div class="cleaning-card">
      <h4 style="margin-bottom:4px"><span class="icon" style="background:#d97706">&#8599;</span> Amount vs Year</h4>
      <p style="font-size:12px;color:#57606a;margin-bottom:12px">
        Each dot is one funding deal. The red trend line shows a <strong>slight upward slope</strong> — deal sizes
        have been slowly growing year over year. The wide vertical spread at each year confirms high variability;
        both tiny seed rounds and billion-dollar deals happen every year.
      </p>
      <img src="data:image/png;base64,{b64['c_amt_year']}" alt="Amount vs Year" style="width:100%;border-radius:4px">
    </div>

    <!-- C3: Amount vs Investment Type -->
    <div class="cleaning-card">
      <h4 style="margin-bottom:4px"><span class="icon" style="background:#15803d">CAT</span> Amount vs Investment Type</h4>
      <p style="font-size:12px;color:#57606a;margin-bottom:12px">
        Clear relationship: <strong>later-stage rounds raise more money</strong>. Series C, D, E, F show progressively
        higher medians. <strong>Private Equity</strong> has the highest median and widest spread.
        <strong>Seed Funding</strong> clusters at the lower end. The green median labels show actual dollar values.
      </p>
      <img src="data:image/png;base64,{b64['c_amt_inv']}" alt="Amount vs Investment Type" style="width:100%;border-radius:4px">
    </div>

    <!-- C4: Amount vs City -->
    <div class="cleaning-card">
      <h4 style="margin-bottom:4px"><span class="icon" style="background:#0e7490">CAT</span> Amount vs City</h4>
      <p style="font-size:12px;color:#57606a;margin-bottom:12px">
        <strong>Mumbai</strong> has the highest median deal size, followed closely by <strong>Bangalore</strong>.
        <strong>Chennai</strong> and <strong>Pune</strong> show lower medians but fewer outliers.
        <strong>New Delhi</strong> has the widest spread — a mix of small and very large deals.
        City of operation has a moderate influence on funding size.
      </p>
      <img src="data:image/png;base64,{b64['c_amt_city']}" alt="Amount vs City" style="width:100%;border-radius:4px">
    </div>

    <!-- C5: Amount vs Industry -->
    <div class="cleaning-card">
      <h4 style="margin-bottom:4px"><span class="icon" style="background:#be185d">CAT</span> Amount vs Industry</h4>
      <p style="font-size:12px;color:#57606a;margin-bottom:12px">
        <strong>Technology</strong> and <strong>E-Commerce</strong> industries attract the largest median deals.
        <strong>Consumer Internet</strong> — despite having the most deals — has a lower median funding amount,
        suggesting it is dominated by many small early-stage rounds. <strong>Finance</strong> shows the widest
        spread, containing both micro-deals and large PE investments.
      </p>
      <img src="data:image/png;base64,{b64['c_amt_ind']}" alt="Amount vs Industry" style="width:100%;border-radius:4px">
    </div>

    <!-- C6: City vs Investment Type -->
    <div class="cleaning-card">
      <h4 style="margin-bottom:4px"><span class="icon" style="background:#7c5cd8">CAT</span> City vs Investment Type</h4>
      <p style="font-size:12px;color:#57606a;margin-bottom:12px">
        <strong>Bangalore</strong> and <strong>Mumbai</strong> have the most diversified investment type mix.
        <strong>Seed Funding</strong> is the dominant type across all cities.
        <strong>Private Equity</strong> is notably higher in Mumbai — consistent with it being India's financial capital.
        <strong>Gurgaon</strong> shows a heavier skew towards Seed rounds relative to its total deal count.
      </p>
      <img src="data:image/png;base64,{b64['c_city_inv']}" alt="City vs Investment Type" style="width:100%;border-radius:4px">
    </div>

    <!-- C7: Industry funding trend over years -->
    <div class="cleaning-card">
      <h4 style="margin-bottom:4px"><span class="icon" style="background:#d97706">&#8599;</span> Industry Funding Trend over Years</h4>
      <p style="font-size:12px;color:#57606a;margin-bottom:12px">
        How the total funding raised by the top 4 industries evolved year over year.
        <strong>Consumer Internet</strong> saw a sharp spike around 2017–2018 then dropped.
        <strong>Technology</strong> funding has grown more steadily.
        This reveals which sectors were hot at different points in time.
      </p>
      <img src="data:image/png;base64,{b64['c_ind_trend']}" alt="Industry Trend" style="width:100%;border-radius:4px">
    </div>

  </div>

  <h2 id="kpis">Key Performance Indicators (KPIs)</h2>

  <!-- KPI Group 1: Funding Overview -->
  <div style="font-size:11px;font-weight:700;text-transform:uppercase;letter-spacing:.07em;color:#57606a;margin-bottom:10px">Funding Overview</div>
  <div class="kpi-grid" style="margin-bottom:28px">
    <div class="kpi" style="border-top:3px solid #3b82d4">
      <div class="label">Total Funding Raised</div>
      <div class="value">$38.1B</div>
      <div class="sub">across all deals</div>
    </div>
    <div class="kpi" style="border-top:3px solid #3b82d4">
      <div class="label">Total Deals</div>
      <div class="value">3,044</div>
      <div class="sub">funding rounds</div>
    </div>
    <div class="kpi" style="border-top:3px solid #3b82d4">
      <div class="label">Average Deal Size</div>
      <div class="value">$18.4M</div>
      <div class="sub">mean per deal</div>
    </div>
    <div class="kpi" style="border-top:3px solid #3b82d4">
      <div class="label">Median Deal Size</div>
      <div class="value">$1.7M</div>
      <div class="sub">50th percentile</div>
    </div>
    <div class="kpi" style="border-top:3px solid #3b82d4">
      <div class="label">Largest Single Deal</div>
      <div class="value">$3.9B</div>
      <div class="sub">Rapido Bike Taxi</div>
    </div>
    <div class="kpi" style="border-top:3px solid #3b82d4">
      <div class="label">Smallest Deal</div>
      <div class="value">$16K</div>
      <div class="sub">minimum recorded</div>
    </div>
  </div>

  <!-- KPI Group 2: Data Coverage -->
  <div style="font-size:11px;font-weight:700;text-transform:uppercase;letter-spacing:.07em;color:#57606a;margin-bottom:10px">Data Coverage</div>
  <div class="kpi-grid" style="margin-bottom:28px">
    <div class="kpi" style="border-top:3px solid #7c5cd8">
      <div class="label">Unique Startups</div>
      <div class="value">2,459</div>
      <div class="sub">distinct companies</div>
    </div>
    <div class="kpi" style="border-top:3px solid #7c5cd8">
      <div class="label">Unique Investors</div>
      <div class="value">2,412</div>
      <div class="sub">distinct investors</div>
    </div>
    <div class="kpi" style="border-top:3px solid #7c5cd8">
      <div class="label">Unique Industries</div>
      <div class="value">821</div>
      <div class="sub">sector categories</div>
    </div>
    <div class="kpi" style="border-top:3px solid #7c5cd8">
      <div class="label">Unique Cities</div>
      <div class="value">112</div>
      <div class="sub">locations</div>
    </div>
    <div class="kpi" style="border-top:3px solid #7c5cd8">
      <div class="label">Years Covered</div>
      <div class="value">2015–2020</div>
      <div class="sub">6 year span</div>
    </div>
    <div class="kpi" style="border-top:3px solid #7c5cd8">
      <div class="label">Deals with Amount</div>
      <div class="value">67.8%</div>
      <div class="sub">2,065 of 3,044 deals</div>
    </div>
  </div>

  <!-- KPI Group 3: Top Performers -->
  <div style="font-size:11px;font-weight:700;text-transform:uppercase;letter-spacing:.07em;color:#57606a;margin-bottom:10px">Top Performers</div>
  <div class="kpi-grid" style="margin-bottom:28px">
    <div class="kpi" style="border-top:3px solid #15803d">
      <div class="label">Most Funded Startup</div>
      <div class="value" style="font-size:16px">Flipkart</div>
      <div class="sub">$4.06B raised</div>
    </div>
    <div class="kpi" style="border-top:3px solid #15803d">
      <div class="label">Top City</div>
      <div class="value" style="font-size:16px">Bangalore</div>
      <div class="sub">700 deals</div>
    </div>
    <div class="kpi" style="border-top:3px solid #15803d">
      <div class="label">Top Industry</div>
      <div class="value" style="font-size:16px">Consumer Internet</div>
      <div class="sub">941 deals</div>
    </div>
    <div class="kpi" style="border-top:3px solid #15803d">
      <div class="label">Top Investment Type</div>
      <div class="value" style="font-size:16px">Private Equity</div>
      <div class="sub">1,356 deals</div>
    </div>
    <div class="kpi" style="border-top:3px solid #15803d">
      <div class="label">Peak Activity Year</div>
      <div class="value">2016</div>
      <div class="sub">993 deals recorded</div>
    </div>
    <div class="kpi" style="border-top:3px solid #15803d">
      <div class="label">Best Funding Growth</div>
      <div class="value">+172%</div>
      <div class="sub">year-on-year in 2017</div>
    </div>
  </div>

  <h2 id="metrics">Key Metrics</h2>
  <div class="kpi-grid">
    <div class="kpi"><div class="label">Total Deals</div><div class="value">3,043</div><div class="sub">funding rounds</div></div>
    <div class="kpi"><div class="label">Deals with Amount</div><div class="value">2,064</div><div class="sub">68% of all deals</div></div>
    <div class="kpi"><div class="label">Total Funding Raised</div><div class="value">$38.1B</div><div class="sub">USD combined</div></div>
    <div class="kpi"><div class="label">Average Deal Size</div><div class="value">$18.4M</div><div class="sub">mean per deal</div></div>
    <div class="kpi"><div class="label">Median Deal Size</div><div class="value">$1.7M</div><div class="sub">50th percentile</div></div>
    <div class="kpi"><div class="label">Largest Single Deal</div><div class="value">$3.9B</div><div class="sub">Rapido Bike Taxi</div></div>
  </div>

  <h2 id="charts">Charts</h2>
  <div class="charts-grid">

    <div class="chart-card">
      <h3>Top 10 Industries by Number of Deals</h3>
      <img src="data:image/png;base64,{b64['industries']}" alt="Top Industries">
    </div>

    <div class="chart-card">
      <h3>Top 10 Cities by Number of Deals</h3>
      <img src="data:image/png;base64,{b64['cities']}" alt="Top Cities">
    </div>

    <div class="chart-card">
      <h3>Investment Type Distribution</h3>
      <img src="data:image/png;base64,{b64['inv_types']}" alt="Investment Types">
    </div>

    <div class="chart-card">
      <h3>Top 10 Funded Startups</h3>
      <img src="data:image/png;base64,{b64['startups']}" alt="Top Startups">
    </div>

    <div class="chart-card wide">
      <h3>Monthly Deal Volume Over Time</h3>
      <img src="data:image/png;base64,{b64['monthly']}" alt="Monthly Trend">
    </div>

    <div class="chart-card wide">
      <h3>Yearly Total Funding (USD)</h3>
      <img src="data:image/png;base64,{b64['yearly']}" alt="Yearly Funding">
    </div>

  </div>

  <h2 id="industries">Top 10 Industries</h2>
  <table>
    <thead><tr><th>#</th><th>Industry</th><th>Deals</th></tr></thead>
    <tbody>
      <tr><td>1</td><td>Consumer Internet</td><td><span class="badge badge-blue">942</span></td></tr>
      <tr><td>2</td><td>Technology</td><td><span class="badge badge-blue">478</span></td></tr>
      <tr><td>3</td><td>Ecommerce</td><td><span class="badge badge-blue">258</span></td></tr>
      <tr><td>4</td><td>Healthcare</td><td><span class="badge badge-blue">71</span></td></tr>
      <tr><td>5</td><td>Finance</td><td><span class="badge badge-blue">62</span></td></tr>
      <tr><td>6</td><td>E-Commerce</td><td><span class="badge badge-blue">41</span></td></tr>
      <tr><td>7</td><td>Logistics</td><td><span class="badge badge-blue">32</span></td></tr>
      <tr><td>8</td><td>Education</td><td><span class="badge badge-blue">24</span></td></tr>
      <tr><td>9</td><td>Food &amp; Beverage</td><td><span class="badge badge-blue">23</span></td></tr>
      <tr><td>10</td><td>Ed-Tech</td><td><span class="badge badge-blue">15</span></td></tr>
    </tbody>
  </table>

  <h2 id="cities">Top 10 Cities</h2>
  <table>
    <thead><tr><th>#</th><th>City</th><th>Deals</th></tr></thead>
    <tbody>
      <tr><td>1</td><td>Bangalore</td><td><span class="badge badge-green">700</span></td></tr>
      <tr><td>2</td><td>Mumbai</td><td><span class="badge badge-green">567</span></td></tr>
      <tr><td>3</td><td>New Delhi</td><td><span class="badge badge-green">420</span></td></tr>
      <tr><td>4</td><td>Gurgaon</td><td><span class="badge badge-green">287</span></td></tr>
      <tr><td>5</td><td>Bengaluru</td><td><span class="badge badge-green">141</span></td></tr>
      <tr><td>6</td><td>Pune</td><td><span class="badge badge-green">105</span></td></tr>
      <tr><td>7</td><td>Hyderabad</td><td><span class="badge badge-green">99</span></td></tr>
      <tr><td>8</td><td>Chennai</td><td><span class="badge badge-green">97</span></td></tr>
      <tr><td>9</td><td>Noida</td><td><span class="badge badge-green">92</span></td></tr>
      <tr><td>10</td><td>Gurugram</td><td><span class="badge badge-green">50</span></td></tr>
    </tbody>
  </table>

  <h2 id="startups">Top 10 Funded Startups</h2>
  <table>
    <thead><tr><th>#</th><th>Startup</th><th>Total Funding (USD)</th></tr></thead>
    <tbody>
      <tr><td>1</td><td>Flipkart</td><td>$4,059,700,000</td></tr>
      <tr><td>2</td><td>Rapido Bike Taxi</td><td>$3,900,000,000</td></tr>
      <tr><td>3</td><td>Paytm</td><td>$3,148,950,000</td></tr>
      <tr><td>4</td><td>Ola</td><td>$984,500,000</td></tr>
      <tr><td>5</td><td>Udaan</td><td>$870,000,000</td></tr>
      <tr><td>6</td><td>Snapdeal</td><td>$700,000,000</td></tr>
      <tr><td>7</td><td>Flipkart.com</td><td>$700,000,000</td></tr>
      <tr><td>8</td><td>Ola Cabs</td><td>$669,700,000</td></tr>
      <tr><td>9</td><td>Oyo Rooms</td><td>$635,000,000</td></tr>
      <tr><td>10</td><td>True North</td><td>$600,000,000</td></tr>
    </tbody>
  </table>

  <h2 id="stats">Descriptive Statistics (Amount in USD)</h2>
  <table>
    <thead><tr><th>Metric</th><th>Value</th></tr></thead>
    <tbody>
      <tr><td>Count (deals with amount)</td><td>2,064</td></tr>
      <tr><td>Mean</td><td>$18,437,373</td></tr>
      <tr><td>Standard Deviation</td><td>$121,402,382</td></tr>
      <tr><td>Minimum</td><td>$16,000</td></tr>
      <tr><td>25th Percentile</td><td>$470,000</td></tr>
      <tr><td>Median (50th)</td><td>$1,700,000</td></tr>
      <tr><td>75th Percentile</td><td>$8,000,000</td></tr>
      <tr><td>Maximum</td><td>$3,900,000,000</td></tr>
      <tr><td><strong>Total Funding Raised</strong></td><td><strong>$38,054,737,864</strong></td></tr>
    </tbody>
  </table>

  <h2 id="ai-assist" style="margin-top:48px">AI Assist</h2>

  <div style="background:#fff;border:1px solid #e5e7eb;border-radius:12px;overflow:hidden;margin-bottom:32px">

    <!-- Header -->
    <div style="background:#1f2328;padding:16px 20px;display:flex;align-items:center;gap:12px">
      <div style="width:36px;height:36px;border-radius:50%;background:#3b82d4;display:flex;align-items:center;justify-content:center;font-size:16px;flex-shrink:0">&#129302;</div>
      <div>
        <div style="font-size:14px;font-weight:700;color:#fff">AI Data Assistant</div>
        <div style="font-size:11px;color:#9ba3ad">Ask anything about this dataset &amp; analysis</div>
      </div>
      <div id="ai-status" style="margin-left:auto;font-size:11px;padding:3px 10px;border-radius:12px;background:#374151;color:#9ba3ad">Offline</div>
    </div>

    <!-- API Key input -->
    <div style="padding:14px 20px;background:#f7f8fa;border-bottom:1px solid #e5e7eb;display:flex;gap:10px;align-items:center;flex-wrap:wrap">
      <label style="font-size:12px;font-weight:600;color:#57606a;white-space:nowrap">Groq API Key</label>
      <input id="groq-key" type="password" placeholder="gsk_..." autocomplete="off"
        style="flex:1;min-width:200px;padding:7px 12px;border:1px solid #e5e7eb;border-radius:6px;font-size:12px;font-family:monospace;color:#1f2328;outline:none">
      <button onclick="saveKey()" style="padding:7px 16px;background:#3b82d4;color:#fff;border:none;border-radius:6px;font-size:12px;font-weight:600;cursor:pointer">Connect</button>
      <span style="font-size:11px;color:#57606a">Your key stays in the browser — never sent anywhere except Groq.</span>
    </div>

    <!-- Chat messages -->
    <div id="chat-messages" style="height:380px;overflow-y:auto;padding:20px;display:flex;flex-direction:column;gap:14px;background:#fafbfc">
      <div style="display:flex;gap:10px;align-items:flex-start">
        <div style="width:28px;height:28px;border-radius:50%;background:#3b82d4;display:flex;align-items:center;justify-content:center;font-size:13px;flex-shrink:0">&#129302;</div>
        <div style="background:#fff;border:1px solid #e5e7eb;border-radius:0 10px 10px 10px;padding:10px 14px;max-width:85%;font-size:13px;color:#1f2328;line-height:1.6">
          Hi! I'm your AI data assistant for the <strong>Indian Startup Funding dataset</strong>.<br>
          Enter your Groq API key above to get started, then ask me anything — like:<br>
          <span style="color:#3b82d4;cursor:pointer" onclick="fillQ(this)">"Which city attracted the most funding?"</span><br>
          <span style="color:#3b82d4;cursor:pointer" onclick="fillQ(this)">"What does the distribution of deal sizes look like?"</span><br>
          <span style="color:#3b82d4;cursor:pointer" onclick="fillQ(this)">"Which year had the highest number of deals?"</span>
        </div>
      </div>
    </div>

    <!-- Input box -->
    <div style="padding:14px 20px;border-top:1px solid #e5e7eb;display:flex;gap:10px;background:#fff">
      <input id="chat-input" type="text" placeholder="Ask a question about the data..."
        style="flex:1;padding:9px 14px;border:1px solid #e5e7eb;border-radius:8px;font-size:13px;color:#1f2328;outline:none"
        onkeydown="if(event.key==='Enter' && !event.shiftKey){{event.preventDefault();sendMsg();}}">
      <button onclick="sendMsg()" id="send-btn"
        style="padding:9px 20px;background:#3b82d4;color:#fff;border:none;border-radius:8px;font-size:13px;font-weight:600;cursor:pointer;min-width:70px">Send</button>
    </div>
  </div>

</div><!-- end .container -->
</div><!-- end .page-wrap -->
<footer style="text-align:center;padding:24px;font-size:12px;color:#57606a;border-top:1px solid #e5e7eb;margin-top:48px">
  Made with IBM Bob
</footer>

<script>
// ── Dataset context fed to the AI ─────────────────────────────────────────────
const SYSTEM_PROMPT = `You are an expert data analyst assistant. The user is viewing an analysis report of the Indian Startup Funding Dataset. Here is the full context of the dataset and analysis findings:

DATASET OVERVIEW:
- Name: Indian Startup Funding Dataset
- Total rows: 3,044 funding deals (3,043 after cleaning)
- Columns: Sr No, Date, Startup Name, Industry Vertical, Sub-Vertical, City Location, Investors Name, Investment Type, Amount in USD, Remarks
- Date range: January 2015 to January 2020
- Geography: India

KEY STATISTICS:
- Total funding raised: $38.1 Billion USD
- Average deal size: $18.4 Million USD
- Median deal size: $1.7 Million USD
- Largest deal: $3.9 Billion (Rapido Bike Taxi)
- Smallest deal: $16,000
- Deals with known amount: 2,065 (67.8%)
- Missing amounts: 979 rows (32.2%)

TOP PERFORMERS:
- Most funded startup: Flipkart ($4.06 Billion)
- Top city by deals: Bangalore (700 deals)
- Top industry: Consumer Internet (941 deals)
- Top investment type: Private Equity (1,356 deals)
- Peak year: 2016 (993 deals)
- Best YoY funding growth: 2017 (+172%)
- Worst YoY drop: 2020 (-96%)

TOP 10 INDUSTRIES (by deals): Consumer Internet (942), Technology (478), Ecommerce (258), Healthcare (71), Finance (62), E-Commerce (41), Logistics (32), Education (24), Food & Beverage (23), Ed-Tech (15)

TOP 10 CITIES (by deals): Bangalore (700), Mumbai (567), New Delhi (420), Gurgaon (287), Bengaluru (141), Pune (105), Hyderabad (99), Chennai (97), Noida (92), Gurugram (50)

TOP 10 FUNDED STARTUPS: Flipkart ($4.06B), Rapido Bike Taxi ($3.9B), Paytm ($3.15B), Ola ($984M), Udaan ($870M), Snapdeal ($700M), Flipkart.com ($700M), Ola Cabs ($670M), Oyo Rooms ($635M), True North ($600M)

INVESTMENT TYPES: 54 unique types (after cleaning: 30). Most common: Private Equity (1,356), Seed Funding (1,355), Seed/Angel Funding (107 combined variants)

DATA CLEANING PERFORMED:
- Fixed 69 encoding noise cells (non-breaking space characters)
- Fixed malformed dates (8 found, 2 fully corrected)
- Replaced 18 non-numeric amount values (undisclosed, unknown) with NaN
- Removed 1 row with URL as startup name
- Merged 54 investment type variants to 30 standard labels
- Merged 112 city name variants to 80 (Bengaluru→Bangalore, Gurugram→Gurgaon)
- Standardised industry variants (eCommerce→E-Commerce, Fin-Tech→FinTech, etc.)
- No duplicate rows found

DISTRIBUTION INSIGHTS:
- Amount distribution is right-skewed and log-normal (most deals small, few mega-deals)
- Deal volume peaked in 2016, declined in 2019-2020
- No strong monthly seasonality in deal activity

CORRELATION INSIGHTS:
- Amount vs Year: slight positive correlation — deals grew slightly larger over time
- Investment type strongly correlates with amount: later-stage rounds (Series C/D/E, PE) raise significantly more
- Mumbai has highest median deal size among cities
- Consumer Internet has most deals but lower median amount (many small rounds)
- Technology and E-Commerce industries attract larger deals on average

Answer questions clearly and concisely. When relevant, cite specific numbers from the data. If a question is outside the scope of this dataset, say so politely.`;

let apiKey = "";
let messages = [];

function saveKey() {{
  const k = document.getElementById("groq-key").value.trim();
  if (!k.startsWith("gsk_")) {{
    alert("Please enter a valid Groq API key starting with gsk_");
    return;
  }}
  apiKey = k;
  document.getElementById("ai-status").textContent = "Connected";
  document.getElementById("ai-status").style.background = "#166534";
  document.getElementById("ai-status").style.color = "#dcfce7";
  addBubble("assistant", "Connected! You can now ask me questions about the Indian Startup Funding dataset.");
}}

function fillQ(el) {{
  document.getElementById("chat-input").value = el.textContent.replace(/"/g,"");
  document.getElementById("chat-input").focus();
}}

function addBubble(role, text) {{
  const wrap = document.getElementById("chat-messages");
  const isUser = role === "user";
  const div = document.createElement("div");
  div.style.cssText = "display:flex;gap:10px;align-items:flex-start;" + (isUser ? "flex-direction:row-reverse" : "");
  const avatar = document.createElement("div");
  avatar.style.cssText = "width:28px;height:28px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:12px;flex-shrink:0;font-weight:700;";
  if (isUser) {{
    avatar.style.background = "#7c5cd8"; avatar.style.color = "#fff"; avatar.textContent = "You";
  }} else {{
    avatar.style.background = "#3b82d4"; avatar.style.color = "#fff"; avatar.textContent = "🤖";
  }}
  const bubble = document.createElement("div");
  bubble.style.cssText = isUser
    ? "background:#3b82d4;color:#fff;border-radius:10px 0 10px 10px;padding:10px 14px;max-width:80%;font-size:13px;line-height:1.6;white-space:pre-wrap"
    : "background:#fff;border:1px solid #e5e7eb;border-radius:0 10px 10px 10px;padding:10px 14px;max-width:85%;font-size:13px;color:#1f2328;line-height:1.6;white-space:pre-wrap";
  bubble.textContent = text;
  div.appendChild(avatar);
  div.appendChild(bubble);
  wrap.appendChild(div);
  wrap.scrollTop = wrap.scrollHeight;
  return bubble;
}}

function addTyping() {{
  const wrap = document.getElementById("chat-messages");
  const div = document.createElement("div");
  div.id = "typing-indicator";
  div.style.cssText = "display:flex;gap:10px;align-items:flex-start";
  div.innerHTML = '<div style="width:28px;height:28px;border-radius:50%;background:#3b82d4;display:flex;align-items:center;justify-content:center;font-size:13px;flex-shrink:0">&#129302;</div><div style="background:#fff;border:1px solid #e5e7eb;border-radius:0 10px 10px 10px;padding:10px 14px;font-size:13px;color:#57606a">Thinking...</div>';
  wrap.appendChild(div);
  wrap.scrollTop = wrap.scrollHeight;
}}

async function sendMsg() {{
  if (!apiKey) {{ alert("Please enter and connect your Groq API key first."); return; }}
  const input = document.getElementById("chat-input");
  const q = input.value.trim();
  if (!q) return;
  input.value = "";
  document.getElementById("send-btn").disabled = true;
  document.getElementById("send-btn").textContent = "...";

  addBubble("user", q);
  messages.push({{ role: "user", content: q }});
  addTyping();

  try {{
    const res = await fetch("https://api.groq.com/openai/v1/chat/completions", {{
      method: "POST",
      headers: {{
        "Content-Type": "application/json",
        "Authorization": "Bearer " + apiKey
      }},
      body: JSON.stringify({{
        model: "llama3-8b-8192",
        messages: [
          {{ role: "system", content: SYSTEM_PROMPT }},
          ...messages
        ],
        temperature: 0.4,
        max_tokens: 1024
      }})
    }});

    const data = await res.json();
    document.getElementById("typing-indicator")?.remove();

    if (data.error) {{
      addBubble("assistant", "Error: " + data.error.message);
    }} else {{
      const reply = data.choices[0].message.content;
      messages.push({{ role: "assistant", content: reply }});
      addBubble("assistant", reply);
    }}
  }} catch(e) {{
    document.getElementById("typing-indicator")?.remove();
    addBubble("assistant", "Network error: " + e.message + ". Please check your API key and internet connection.");
  }}

  document.getElementById("send-btn").disabled = false;
  document.getElementById("send-btn").textContent = "Send";
}}
</script>

</body>
</html>"""

with open("results.html", "w", encoding="utf-8") as f:
    f.write(html)

print(f"results.html written — {len(html)/1024:.0f} KB")
