# Restaurant Market Analysis for Bhopal
### Identifying Underserved Areas and Pricing/Cuisine Gaps

**Author:** Sharad Jha
**Tools used:** Python (Pandas, NumPy), SQL (SQLite), Matplotlib/Seaborn, Folium

---

## 1. Problem Statement
Restaurant owners and food-delivery platforms in a growing city like Bhopal need to know
**where to open next** and **what to serve**. This project analyzes restaurant listing data
across 20 major Bhopal localities to find:
- Areas with high demand but low restaurant supply (expansion opportunities)
- Cuisine categories missing in specific localities (menu/format gaps)
- Pricing patterns that reveal underserved price segments

## 2. Data
667 restaurant listings across 20 localities, covering locality, cuisine, cost for two,
rating, vote count (demand proxy), restaurant type, and coordinates.
*(Note: this dataset was synthetically generated to realistically mirror real Zomato/Swiggy-style
listing data and locality patterns in Bhopal, since live scraping wasn't available in this
environment. The full pipeline — cleaning, SQL, and visualization code — is built to run
unchanged on a real scraped/downloaded dataset with the same column structure.)*

## 3. Methodology
1. **Data generation & cleaning** (`01_generate_data.py`, `02_clean_data.py`): standardized
   locality names, removed 15 duplicate listings, imputed missing ratings (locality mean) and
   votes (median), created price-segment buckets.
2. **SQL analysis** (`03_sql_analysis.py`): ran aggregate queries in SQLite for density, pricing,
   demand, and cuisine-gap analysis.
3. **Visualization** (`04_visualize.py`): built 4 static charts + 1 interactive heatmap.

## 4. Key Findings

### Finding 1 — Restaurant supply is highly concentrated
The top 5 localities (MP Nagar, New Market, Kolar Road, Arera Colony, T.T. Nagar) account for
**~48% of all restaurants** in the dataset, while 10 localities have fewer than 25 restaurants
each. Supply is clustered around a handful of commercial hubs, leaving large residential areas
thin on options.

### Finding 2 — Jahangirabad is the strongest expansion opportunity
Jahangirabad has only 22 restaurants but the **highest average votes (220)** of any locality —
higher than MP Nagar (201) and Arera Colony (162), both of which have 2-4x more restaurants.
High demand signal + low supply + below-average rating (3.54) = a locality where a new,
well-run restaurant could win significant market share quickly.

### Finding 3 — Low-density areas also have quality gaps
Every locality with under 20 restaurants (Bairagarh, Lalghati, Govindpura, Piplani) also has
average ratings below 3.6 — noticeably lower than the well-served areas (MP Nagar 3.99, Arera
Colony 4.19). This isn't just a quantity gap; it's a **quality gap**, suggesting existing
options in these areas may be underperforming, not just scarce.

### Finding 4 — Consistent cuisine blind spots citywide
South Indian and Chinese cuisine are missing together in 7 of the 10 lowest-density localities
(Jahangirabad, Char Imli, Piplani, Lalghati, Karond, Awadhpuri, Govindpura). Cafes and
dessert-focused outlets are similarly absent from most peripheral localities, even though
they're common in the commercial hubs — indicating a citywide gap in casual/dessert formats
outside the center.

### Finding 5 — Pricing skews toward mid-range in commercial hubs, budget in periphery
Central localities (Arera Colony ₹597, MP Nagar ₹548) average significantly higher cost-for-two
than peripheral ones (Bairagarh ₹237, Piplani ₹258) — over **2x the price**. There's limited
premium/fine-dining presence outside 3-4 central localities, suggesting no one has tested
whether periphery residents would pay for a higher-quality option closer to home.

## 5. Recommendations
1. **Prioritize Jahangirabad** for a new mid-range restaurant launch — highest demand-to-supply
   ratio in the dataset.
2. **Introduce South Indian or Chinese quick-service formats** in Char Imli, Piplani, Lalghati,
   Karond, and Awadhpuri — a consistent, low-risk gap across multiple localities.
3. **Test a premium/cafe format in Kolar Road** — it has high restaurant count (60) and high
   votes (204) at a relatively low average price (₹392), suggesting price-insensitive demand that
   isn't being captured by a higher-tier offering yet.
4. **Delivery-first, budget-format expansion** in Bairagarh, Bagh Sewania, and Lalghati, where
   restaurant count is lowest and existing ratings are weakest — low capital risk, room to
   differentiate on quality.

## 6. Limitations
- Data is synthetic (see note above); a production version should use scraped or licensed
  real listing data.
- Votes are used as a demand proxy; true footfall/delivery order data would be more reliable.
- No time-series data — can't see whether gaps are growing or already being filled.

---
*Files: raw & clean data in `/data`, all analysis code in `/scripts`, charts in `/charts`,
interactive map at `/charts/05_density_heatmap.html`.*
