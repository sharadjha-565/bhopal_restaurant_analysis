"""
01_generate_data.py
--------------------
Generates a realistic restaurant listings dataset for Bhopal, modeled after
the structure of real Zomato/Swiggy exports (locality, cuisine, cost, rating,
votes, type, lat/long).

NOTE: This is SYNTHETIC data built to realistically mimic real listing
patterns (locality restaurant density, price ranges, cuisine popularity in
Bhopal). If you have access to a real scraped/downloaded dataset (Kaggle,
data.gov.in, or your own scrape), replace this script's output
(data/bhopal_restaurants_raw.csv) with your real file, keeping the same
column names, and the rest of the pipeline (02, 03, 04) will work unchanged.
"""

import os
import pandas as pd
import numpy as np

np.random.seed(42)

# Resolve paths relative to this script's location, so the project runs
# correctly no matter where it's unzipped on your computer.
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
BASE_DIR = os.path.dirname(SCRIPT_DIR)
DATA_DIR = os.path.join(BASE_DIR, "data")
os.makedirs(DATA_DIR, exist_ok=True)

# Real Bhopal localities (well known areas across the city)
localities = [
    "MP Nagar", "New Market", "Arera Colony", "Kolar Road", "Hoshangabad Road",
    "Shahpura", "Bittan Market", "Habibganj", "Bagh Sewania", "Ayodhya Bypass",
    "Govindpura", "Bairagarh", "Char Imli", "Jahangirabad", "T.T. Nagar",
    "Chuna Bhatti", "Piplani", "Lalghati", "Karond", "Awadhpuri"
]

# Approx lat/long centers for the localities (for mapping)
locality_coords = {
    "MP Nagar": (23.2337, 77.4340), "New Market": (23.2372, 77.4008),
    "Arera Colony": (23.2245, 77.4419), "Kolar Road": (23.1780, 77.4180),
    "Hoshangabad Road": (23.1900, 77.4550), "Shahpura": (23.2000, 77.4350),
    "Bittan Market": (23.2280, 77.4270), "Habibganj": (23.2290, 77.4380),
    "Bagh Sewania": (23.1600, 77.4700), "Ayodhya Bypass": (23.2450, 77.4650),
    "Govindpura": (23.2450, 77.4600), "Bairagarh": (23.2800, 77.3450),
    "Char Imli": (23.2350, 77.4000), "Jahangirabad": (23.2550, 77.4150),
    "T.T. Nagar": (23.2330, 77.3980), "Chuna Bhatti": (23.2000, 77.4450),
    "Piplani": (23.2600, 77.4750), "Lalghati": (23.2750, 77.3800),
    "Karond": (23.2850, 77.4250), "Awadhpuri": (23.2150, 77.4600),
}

cuisines = [
    "North Indian", "South Indian", "Chinese", "Continental", "Fast Food",
    "Street Food", "Cafe", "Bakery", "Italian", "Mughlai", "Desserts",
    "South Indian, Chinese", "North Indian, Mughlai", "Pizza", "Biryani"
]

restaurant_types = ["Dine-in", "Delivery Only", "Cafe", "Quick Bites", "Dine-in, Delivery"]

# Give each locality a different "profile" so the data has realistic patterns
# (some localities are commercial hubs -> more restaurants, higher price;
#  some are residential -> fewer, cheaper, more delivery-only)
locality_profile = {
    "MP Nagar": {"count": 85, "price_mean": 550, "rating_mean": 4.0},
    "New Market": {"count": 70, "price_mean": 500, "rating_mean": 3.9},
    "Arera Colony": {"count": 55, "price_mean": 600, "rating_mean": 4.1},
    "Kolar Road": {"count": 60, "price_mean": 400, "rating_mean": 3.7},
    "Hoshangabad Road": {"count": 40, "price_mean": 450, "rating_mean": 3.8},
    "Shahpura": {"count": 35, "price_mean": 420, "rating_mean": 3.8},
    "Bittan Market": {"count": 30, "price_mean": 480, "rating_mean": 3.9},
    "Habibganj": {"count": 45, "price_mean": 520, "rating_mean": 4.0},
    "Bagh Sewania": {"count": 12, "price_mean": 300, "rating_mean": 3.5},
    "Ayodhya Bypass": {"count": 38, "price_mean": 470, "rating_mean": 3.9},
    "Govindpura": {"count": 20, "price_mean": 320, "rating_mean": 3.6},
    "Bairagarh": {"count": 15, "price_mean": 300, "rating_mean": 3.5},
    "Char Imli": {"count": 18, "price_mean": 350, "rating_mean": 3.7},
    "Jahangirabad": {"count": 22, "price_mean": 330, "rating_mean": 3.6},
    "T.T. Nagar": {"count": 50, "price_mean": 500, "rating_mean": 3.9},
    "Chuna Bhatti": {"count": 14, "price_mean": 310, "rating_mean": 3.5},
    "Piplani": {"count": 10, "price_mean": 280, "rating_mean": 3.4},
    "Lalghati": {"count": 13, "price_mean": 290, "rating_mean": 3.4},
    "Karond": {"count": 16, "price_mean": 300, "rating_mean": 3.5},
    "Awadhpuri": {"count": 19, "price_mean": 340, "rating_mean": 3.6},
}

rows = []
rid = 1000
for loc, prof in locality_profile.items():
    lat_c, lon_c = locality_coords[loc]
    n = prof["count"]
    # each locality gets a random subset of cuisines, with North Indian/Fast Food
    # dominating everywhere (realistic pattern) and 1-2 "gap" cuisines missing
    available_cuisines = np.random.choice(cuisines, size=len(cuisines) - np.random.randint(2, 5), replace=False)

    for i in range(n):
        cost = max(80, np.random.normal(prof["price_mean"], 120))
        rating = np.clip(np.random.normal(prof["rating_mean"], 0.4), 1.0, 5.0)
        votes = int(max(3, np.random.exponential(150) * (rating / 3.5)))
        cuisine = np.random.choice(available_cuisines)
        rtype = np.random.choice(restaurant_types, p=[0.45, 0.2, 0.15, 0.15, 0.05])
        lat = lat_c + np.random.normal(0, 0.006)
        lon = lon_c + np.random.normal(0, 0.006)

        rows.append({
            "restaurant_id": rid,
            "name": f"{cuisine.split(',')[0].strip()} Point {rid}",
            "locality": loc,
            "cuisine": cuisine,
            "cost_for_two": round(cost, -1),  # round to nearest 10
            "rating": round(rating, 1),
            "votes": votes,
            "restaurant_type": rtype,
            "latitude": round(lat, 6),
            "longitude": round(lon, 6),
        })
        rid += 1

df = pd.DataFrame(rows)

# Inject realistic messiness (duplicates, missing values, inconsistent casing)
# -- this mirrors real scraped data and gives the cleaning step something to do
dupe_sample = df.sample(15, random_state=1)
df = pd.concat([df, dupe_sample], ignore_index=True)

missing_idx = df.sample(frac=0.03, random_state=2).index
df.loc[missing_idx, "rating"] = np.nan

missing_votes_idx = df.sample(frac=0.02, random_state=3).index
df.loc[missing_votes_idx, "votes"] = np.nan

case_idx = df.sample(frac=0.1, random_state=4).index
df.loc[case_idx, "locality"] = df.loc[case_idx, "locality"].str.upper()

out_path = os.path.join(DATA_DIR, "bhopal_restaurants_raw.csv")
df.to_csv(out_path, index=False)
print(f"Generated {len(df)} rows -> {out_path}")
print(df.head())
