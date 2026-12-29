import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
n = 500
df = pd.DataFrame({
    "order_date": pd.to_datetime("2026-01-01") + pd.to_timedelta(rng.integers(0, 360, n), unit="D"),
    "category": rng.choice(["Electronics", "Clothing", "Grocery", "Furniture"], n),
    "region": rng.choice(["North", "South", "East", "West"], n),
    "quantity": rng.integers(1, 6, n),
    "revenue": rng.normal(2000, 400, n).round(2),
})
df.loc[[25, 260, 410], "revenue"] = [15000, 18000, 16500]  # planted outliers
df.sort_values("order_date").to_csv("sales.csv", index=False)
print("Created sales.csv")