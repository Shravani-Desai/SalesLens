import pandas as pd
import numpy as np
from faker import Faker
import random
import os

fake = Faker()
np.random.seed(42)
random.seed(42)

# --- Config ---
NUM_ORDERS = 150_000
START_DATE = "2022-01-01"
END_DATE   = "2024-12-31"
OUTPUT_DIR = "data/raw"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# --- Products table ---
categories = {
    "Electronics":    ["Laptop", "Headphones", "Smartwatch", "Tablet", "Charger"],
    "Clothing":       ["T-Shirt", "Jeans", "Jacket", "Sneakers", "Socks"],
    "Home & Kitchen": ["Blender", "Air Fryer", "Cookware Set", "Knife Set", "Toaster"],
    "Beauty":         ["Moisturiser", "Serum", "Lip Balm", "Sunscreen", "Foundation"],
    "Sports":         ["Yoga Mat", "Resistance Bands", "Water Bottle", "Jump Rope", "Dumbbells"],
    "Books":          ["Fiction Novel", "Self-Help", "Cookbook", "Biography", "Science"],
    "Toys":           ["Building Blocks", "Puzzle", "Board Game", "Action Figure", "Doll"],
    "Grocery":        ["Protein Bar", "Coffee Beans", "Olive Oil", "Honey", "Pasta"],
}

price_ranges = {
    "Electronics": (30, 1200), "Clothing": (10, 150),
    "Home & Kitchen": (20, 300), "Beauty": (8, 80),
    "Sports": (10, 120), "Books": (8, 40),
    "Toys": (10, 100), "Grocery": (3, 30),
}

products = []
product_id = 1
for cat, items in categories.items():
    for item in items:
        lo, hi = price_ranges[cat]
        products.append({
            "product_id": f"P{product_id:04d}",
            "product_name": item,
            "category": cat,
            "base_price": round(random.uniform(lo, hi), 2),
        })
        product_id += 1

products_df = pd.DataFrame(products)
products_df.to_csv(f"{OUTPUT_DIR}/products.csv", index=False)
print(f"products.csv → {len(products_df)} rows")

# --- Regions table ---
regions_data = {
    "region_id":   ["R01","R02","R03","R04","R05","R06"],
    "region_name": ["North","South","East","West","Central","Northeast"],
    "country":     ["India"] * 6,
    "population_m":[220, 250, 300, 180, 150, 120],
}
regions_df = pd.DataFrame(regions_data)
regions_df.to_csv(f"{OUTPUT_DIR}/regions.csv", index=False)
print(f"regions.csv → {len(regions_df)} rows")

# --- Sales table ---
dates = pd.date_range(START_DATE, END_DATE)

# Seasonal weight: Q4 peaks (Oct-Dec), dip in Feb
def seasonal_weight(date):
    m = date.month
    weights = {1:0.8,2:0.65,3:0.85,4:0.9,5:0.95,6:1.0,
               7:1.05,8:1.1,9:1.0,10:1.2,11:1.5,12:1.6}
    return weights[m]

date_weights = np.array([seasonal_weight(d) for d in dates])
date_weights /= date_weights.sum()

sampled_dates = np.random.choice(dates, size=NUM_ORDERS, p=date_weights)

product_ids  = products_df["product_id"].tolist()
region_ids   = regions_df["region_id"].tolist()
region_weights = [0.22, 0.20, 0.18, 0.16, 0.13, 0.11]  # North most populous

sales = []
for i, date in enumerate(sampled_dates):
    pid   = random.choice(product_ids)
    price = float(products_df.loc[products_df.product_id == pid, "base_price"].values[0])
    discount = random.choice([0, 0, 0, 5, 10, 15, 20])   # 70% no discount
    qty   = random.choices([1,2,3,4,5], weights=[50,25,12,8,5])[0]
    final_price = round(price * (1 - discount/100), 2)
    sales.append({
        "order_id":   f"ORD{i+1:07d}",
        "date":       str(date)[:10],
        "product_id": pid,
        "region_id":  random.choices(region_ids, weights=region_weights)[0],
        "quantity":   qty,
        "unit_price": final_price,
        "discount_pct": discount,
        "revenue":    round(final_price * qty, 2),
    })

sales_df = pd.DataFrame(sales)
sales_df.to_csv(f"{OUTPUT_DIR}/sales.csv", index=False)
print(f"sales.csv → {len(sales_df)} rows")
print("\nDone! All CSVs written to data/raw/")