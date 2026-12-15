from pathlib import Path
import pandas as pd
import numpy as np

Path("data").mkdir(exist_ok=True)
rng = np.random.default_rng(42)
n = 250
df = pd.DataFrame({
    "order_id": range(1001, 1001+n),
    "customer_id": rng.integers(1, 61, n),
    "order_date": pd.date_range("2026-01-01", periods=n, freq="6h").astype(str),
    "city": rng.choice(["Mumbai", "Pune", "Thane", "Nashik"], n),
    "product": rng.choice(["Laptop", "Phone", "Tablet", "Headphones"], n),
    "quantity": rng.integers(1, 5, n),
    "unit_price": rng.choice([499, 999, 1499, 2999, 49999], n),
    "status": rng.choice(["delivered", "shipped", "cancelled"], n)
})
df["amount"] = df["quantity"] * df["unit_price"]
df.loc[[4, 19, 51], "city"] = None
df.loc[[8, 37], "unit_price"] = -10
df = pd.concat([df, df.iloc[[2, 7]]], ignore_index=True)
df.to_csv("data/orders_raw.csv", index=False)
print("Created data/orders_raw.csv")
