# Generador de datos

import pandas as pd
import numpy as np
from pathlib import Path

# ------------------ Configuración ------------------
N_ROWS = 100_000  # genera 100.000 filas
START = np.datetime64("2020-01-01")
END   = np.datetime64("2024-12-31")

categories = [
    "Electronics", "Home & Kitchen", "Fashion", "Beauty",
    "Toys", "Sports", "Books", "Groceries", "Automotive", "Pet Supplies"
]

countries = [
    "USA", "Canada", "Mexico", "Brazil", "UK", "Germany", "France", "Spain",
    "Italy", "Netherlands", "Sweden", "India", "China", "Japan", "Australia",
    "New Zealand", "South Africa", "UAE"
]

price_map = {
    "Electronics":  (50, 1500),
    "Home & Kitchen": (10, 300),
    "Fashion": (5, 200),
    "Beauty": (3, 120),
    "Toys": (5, 150),
    "Sports": (10, 600),
    "Books": (3, 80),
    "Groceries": (1, 50),
    "Automotive": (15, 800),
    "Pet Supplies": (3, 120),
}

rng = np.random.default_rng(42)

def random_date(n):
    span_days = (END - START).astype(int)
    offsets = rng.integers(0, span_days + 1, size=n, dtype=np.int64)
    return (START + offsets.astype("timedelta64[D]")).astype("datetime64[ns]")

def gen_prices(cats):
    lows = np.array([price_map[c][0] for c in cats], dtype=float)
    highs = np.array([price_map[c][1] for c in cats], dtype=float)
    beta_samples = rng.beta(2.0, 5.0, size=len(cats))
    return np.round(lows + (highs - lows) * beta_samples, 2)

# ------------------ Generación ------------------
transaction_id = np.arange(1, N_ROWS + 1, dtype=np.int64)
category = rng.choice(categories, size=N_ROWS, replace=True, 
                      p=[0.15,0.12,0.12,0.08,0.07,0.09,0.07,0.1,0.1,0.1])
country  = rng.choice(countries, size=N_ROWS, replace=True)
date     = random_date(N_ROWS)
quantity = rng.integers(1, 6, size=N_ROWS, dtype=np.int64)
price = gen_prices(category)
total_amount = np.round(price * quantity, 2)

df = pd.DataFrame({
    "transaction_id": transaction_id,
    "date": pd.to_datetime(date),
    "category": category,
    "country": country,
    "price": price,
    "quantity": quantity,
    "total_amount": total_amount,
})

df["year"] = df["date"].dt.year
df["quarter"] = ((df["date"].dt.month - 1) // 3 + 1).astype(int)
df["month"] = df["date"].dt.month

# ------------------ Guardar ------------------
Path("data_raw").mkdir(parents=True, exist_ok=True)
df.to_csv("C:\Users\octav\Desktop\ecommerce_spark_project\data_raw/transactions_2020_2024.csv", index=False)

print("✅ Dataset generado en data_raw/transactions_2020_2024.csv")
print(df.head())
