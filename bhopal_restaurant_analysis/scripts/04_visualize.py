"""
04_visualize.py
----------------
Builds the visual outputs for the analysis:
1. Restaurant density by locality (bar chart)
2. Price vs rating scatter, colored by locality tier
3. Top cuisines (bar chart)
4. Price segment distribution (stacked bar)
5. Interactive density heatmap (Folium)
"""

import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import folium
from folium.plugins import HeatMap

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
BASE_DIR = os.path.dirname(SCRIPT_DIR)
DATA_DIR = os.path.join(BASE_DIR, "data")
OUT = os.path.join(BASE_DIR, "charts")
os.makedirs(OUT, exist_ok=True)

sns.set_theme(style="whitegrid")

df = pd.read_csv(os.path.join(DATA_DIR, "bhopal_restaurants_clean.csv"))
locality_summary = pd.read_csv(os.path.join(DATA_DIR, "locality_summary.csv"))

# ---------------------------------------------------------------
# 1. Restaurant density by locality
# ---------------------------------------------------------------
ls = locality_summary.sort_values("restaurant_count", ascending=False)
colors = ["#d62728" if c < 25 else "#1f77b4" for c in ls["restaurant_count"]]

plt.figure(figsize=(10, 8))
plt.barh(ls["locality"], ls["restaurant_count"], color=colors)
plt.gca().invert_yaxis()
plt.xlabel("Number of Restaurants")
plt.title("Restaurant Density by Locality, Bhopal\n(Red = potentially underserved, <25 restaurants)")
plt.tight_layout()
plt.savefig(os.path.join(OUT, "01_restaurant_density.png"), dpi=150)
plt.close()

# ---------------------------------------------------------------
# 2. Price vs rating scatter
# ---------------------------------------------------------------
plt.figure(figsize=(10, 7))
sns.scatterplot(data=df, x="cost_for_two", y="rating", hue="locality", alpha=0.6, legend=False, palette="tab20")
plt.xlabel("Cost for Two (₹)")
plt.ylabel("Rating")
plt.title("Price vs Rating Across All Bhopal Restaurants")
plt.tight_layout()
plt.savefig(os.path.join(OUT, "02_price_vs_rating.png"), dpi=150)
plt.close()

# ---------------------------------------------------------------
# 3. Top cuisines
# ---------------------------------------------------------------
cuisine_counts = df["cuisine"].value_counts().head(10)
plt.figure(figsize=(9, 6))
sns.barplot(x=cuisine_counts.values, y=cuisine_counts.index, hue=cuisine_counts.index,
            palette="mako", legend=False)
plt.xlabel("Number of Listings")
plt.ylabel("Cuisine")
plt.title("Top 10 Cuisines Across Bhopal")
plt.tight_layout()
plt.savefig(os.path.join(OUT, "03_top_cuisines.png"), dpi=150)
plt.close()

# ---------------------------------------------------------------
# 4. Price segment distribution
# ---------------------------------------------------------------
price_dist = pd.read_csv(os.path.join(DATA_DIR, "price_distribution.csv"))
pivot = price_dist.pivot(index="locality", columns="price_bucket", values="count").fillna(0)
order = ["Budget (<250)", "Mid-range (250-500)", "Premium (500-800)", "Fine Dining (800+)"]
pivot = pivot[[c for c in order if c in pivot.columns]]
pivot = pivot.loc[ls["locality"]]

pivot.plot(kind="barh", stacked=True, figsize=(11, 9), colormap="viridis")
plt.xlabel("Number of Restaurants")
plt.title("Price Segment Distribution by Locality")
plt.legend(title="Price Segment", bbox_to_anchor=(1.02, 1), loc="upper left")
plt.tight_layout()
plt.savefig(os.path.join(OUT, "04_price_segments.png"), dpi=150)
plt.close()

# ---------------------------------------------------------------
# 5. Interactive density heatmap
# ---------------------------------------------------------------
opp = pd.read_csv(os.path.join(DATA_DIR, "opportunity_localities.csv"))
opp_localities = set(opp["locality"])

m = folium.Map(location=[23.2599, 77.4126], zoom_start=12, tiles="cartodbpositron")
heat_data = df[["latitude", "longitude"]].dropna().values.tolist()
HeatMap(heat_data, radius=12, blur=15).add_to(m)

for _, row in locality_summary.iterrows():
    loc = row["locality"]
    match = df.loc[df["locality"] == loc, ["latitude", "longitude"]].mean()
    if match.isna().any():
        continue
    color = "red" if loc in opp_localities else "blue"
    folium.CircleMarker(
        location=[match["latitude"], match["longitude"]],
        radius=6,
        popup=f"{loc}: {int(row['restaurant_count'])} restaurants, avg rating {row['avg_rating']}",
        color=color,
        fill=True,
        fill_opacity=0.8,
    ).add_to(m)

m.save(os.path.join(OUT, "05_density_heatmap.html"))

print(f"All charts saved to {OUT}")
print("Files:", os.listdir(OUT))
