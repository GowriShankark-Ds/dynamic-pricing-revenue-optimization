import pandas as pd
import numpy as np


def generate_data(n_samples=1000):
    np.random.seed(42)

    base_price = np.random.uniform(10, 100, n_samples)
    demand = 200 - (1.5 * base_price) + np.random.normal(0, 10, n_samples)
    competitor_price = base_price + np.random.normal(0, 5, n_samples)
    season = np.random.choice([0, 1], n_samples)  # 0 = normal, 1 = peak

    data = pd.DataFrame({
        "price": base_price,
        "competitor_price": competitor_price,
        "season": season,
        "demand": demand
    })

    return data