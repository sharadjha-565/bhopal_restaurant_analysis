"""
02_clean_data.py
-----------------
Cleans the raw restaurant dataset:
- removes duplicates
- fixes inconsistent locality name casing
- handles missing ratings/votes
- adds derived columns (price bucket)
"""

import os
import pandas as pd

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
BASE_DIR = os.path.dirname(SCRIPT_DIR)
DATA_DIR = os.path.join(BASE_DIR, "data")

df = pd.read_csv(os.path.join(DATA_DIR, "bhopal_restaurants_raw.csv"))
print(f"Raw rows: {len(df)}")

# 1. Standardize text fields
df["locality"] = df["locality"].str.strip().str.title()
df["cuisine"] = df["cuisine"].str.strip()
df["restaurant_type"] = df["restaurant_type"].str.strip()

# 2. Drop exact duplicates (same restaurant_id)
before = len(df)
df = df.drop_duplicates(subset="restaurant_id", keep="first")
print(f"Removed {before - len(df)} duplicate rows")

# 3. Handle missing ratings -> fill with locality average rating
df["rating"] = df.groupby("locality")["rating"].transform(lambda x: x.fillna(x.mean()))
df["rating"] = df["rating"].round(1)

# 4. Handle missing votes -> fill with median votes (votes are skewed, median is safer than mean)
df["votes"] = df["votes"].fillna(df["votes"].median())
df["votes"] = df["votes"].astype(int)

# 5. Price bucket for easier grouping
def price_bucket(cost):
    if cost < 250:
        return "Budget (<250)"
    elif cost < 500:
        return "Mid-range (250-500)"
    elif cost < 800:
        return "Premium (500-800)"
    else:
        return "Fine Dining (800+)"

df["price_bucket"] = df["cost_for_two"].apply(price_bucket)

# 6. Sanity checks
assert df["rating"].isna().sum() == 0
assert df["votes"].isna().sum() == 0
assert df["locality"].nunique() == 20

out_path = os.path.join(DATA_DIR, "bhopal_restaurants_clean.csv")
df.to_csv(out_path, index=False)
print(f"Clean rows: {len(df)}")
print(f"Localities: {df['locality'].nunique()}")
print(f"-> {out_path}")
