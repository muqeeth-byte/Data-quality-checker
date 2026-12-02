"""Creates sales.csv (500 rows) with deliberate problems so students can test the checker."""
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
n = 493
df = pd.DataFrame({
    "order_id": range(1001, 1001 + n),
    "product": rng.choice(["Laptop", "Phone", "Tablet", "Monitor", "Mouse"], n),
    "quantity": rng.integers(1, 10, n),
    "price": rng.integers(200, 90000, n).astype(float),
})

# Problem 1: missing values
df.loc[rng.choice(n, 12, replace=False), "price"] = np.nan
df.loc[rng.choice(n, 3, replace=False), "product"] = np.nan
# Problem 2: negative prices
df.loc[rng.choice(n, 2, replace=False), "price"] = -999
# Problem 3: duplicate rows (7 copies appended)
df = pd.concat([df, df.sample(7, random_state=1)], ignore_index=True)

df.to_csv("sales.csv", index=False)
print("sales.csv created with", len(df), "rows")
