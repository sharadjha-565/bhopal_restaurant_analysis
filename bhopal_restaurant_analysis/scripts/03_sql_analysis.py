"""
03_sql_analysis.py
-------------------
Loads the cleaned dataset into an in-memory SQLite database and runs SQL
queries to answer the core business questions:
1. Restaurant density & pricing by locality
2. Overall cuisine popularity
3. Top-rated but low-density localities (opportunity areas)
4. Cuisine gaps per locality
5. Price bucket distribution by locality
"""

import os
import sqlite3
import pandas as pd

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
BASE_DIR = os.path.dirname(SCRIPT_DIR)
DATA_DIR = os.path.join(BASE_DIR, "data")

df = pd.read_csv(os.path.join(DATA_DIR, "bhopal_restaurants_clean.csv"))

conn = sqlite3.connect(":memory:")
df.to_sql("restaurants", conn, index=False, if_exists="replace")

def run(query):
    return pd.read_sql_query(query, conn)

print("=" * 70)
print("1. RESTAURANT DENSITY & PRICING BY LOCALITY")
print("=" * 70)
density = run("""
    SELECT locality,
           COUNT(*) AS restaurant_count,
           ROUND(AVG(cost_for_two), 0) AS avg_cost_for_two,
           ROUND(AVG(rating), 2) AS avg_rating,
           ROUND(AVG(votes), 0) AS avg_votes
    FROM restaurants
    GROUP BY locality
    ORDER BY restaurant_count DESC
""")
print(density.to_string(index=False))
density.to_csv(os.path.join(DATA_DIR, "locality_summary.csv"), index=False)

print("\n" + "=" * 70)
print("2. CUISINE POPULARITY OVERALL")
print("=" * 70)
cuisine_pop = run("""
    SELECT cuisine, COUNT(*) AS count
    FROM restaurants
    GROUP BY cuisine
    ORDER BY count DESC
    LIMIT 10
""")
print(cuisine_pop.to_string(index=False))

print("\n" + "=" * 70)
print("3. TOP-RATED BUT LOW-DENSITY LOCALITIES (potential opportunity)")
print("=" * 70)
opportunity = run("""
    SELECT locality,
           COUNT(*) AS restaurant_count,
           ROUND(AVG(rating), 2) AS avg_rating,
           ROUND(AVG(votes), 0) AS avg_votes
    FROM restaurants
    GROUP BY locality
    HAVING restaurant_count < 25
    ORDER BY avg_votes DESC
""")
print(opportunity.to_string(index=False))
opportunity.to_csv(os.path.join(DATA_DIR, "opportunity_localities.csv"), index=False)

print("\n" + "=" * 70)
print("4. CUISINE GAP ANALYSIS (per locality, missing popular cuisines)")
print("=" * 70)
top_cuisines = set(cuisine_pop["cuisine"].head(6))
gap_rows = []
for loc in df["locality"].unique():
    present = set(df.loc[df["locality"] == loc, "cuisine"].unique())
    missing = top_cuisines - present
    if missing:
        gap_rows.append({"locality": loc, "missing_popular_cuisines": ", ".join(sorted(missing))})
gap_df = pd.DataFrame(gap_rows).merge(density[["locality", "restaurant_count"]], on="locality")
gap_df = gap_df.sort_values("restaurant_count").drop(columns="restaurant_count")
print(gap_df.to_string(index=False))
gap_df.to_csv(os.path.join(DATA_DIR, "cuisine_gaps.csv"), index=False)

print("\n" + "=" * 70)
print("5. PRICE BUCKET DISTRIBUTION BY LOCALITY")
print("=" * 70)
price_dist = run("""
    SELECT locality, price_bucket, COUNT(*) AS count
    FROM restaurants
    GROUP BY locality, price_bucket
    ORDER BY locality
""")
price_dist.to_csv(os.path.join(DATA_DIR, "price_distribution.csv"), index=False)
print(f"-> saved to {os.path.join(DATA_DIR, 'price_distribution.csv')}")

print(f"\nAll SQL analysis outputs saved to {DATA_DIR}")
conn.close()
