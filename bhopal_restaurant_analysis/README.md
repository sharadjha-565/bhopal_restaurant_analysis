# Bhopal Restaurant Market Analysis

Analyzes 650+ restaurant listings across 20 Bhopal localities to identify
underserved areas, pricing gaps, and cuisine gaps for restaurant/business
expansion decisions. Full write-up in [REPORT.md](REPORT.md).

## How to run

**1. Install Python** (3.9 or newer) if you don't already have it.

**2. Open a terminal in this folder** and install dependencies:
```
pip install -r requirements.txt
```

**3. Run the scripts in order** (each one depends on the previous step's output):
```
python scripts/01_generate_data.py
python scripts/02_clean_data.py
python scripts/03_sql_analysis.py
python scripts/04_visualize.py
```

**4. View the results:**
- `data/` — raw + cleaned CSVs, and all SQL analysis outputs
- `charts/` — 4 PNG charts + `05_density_heatmap.html` (open in any browser)
- `REPORT.md` — full findings and recommendations

## Note on the data
The dataset is synthetically generated (`01_generate_data.py`) to realistically mirror
real Zomato/Swiggy-style listing patterns across real Bhopal localities, since live
scraping wasn't available in the build environment. To use real data instead, replace
`data/bhopal_restaurants_raw.csv` with a real file using the same columns — steps 2-4
run unchanged.

## Tools
Python, Pandas, NumPy, SQLite (SQL), Matplotlib, Seaborn, Folium
