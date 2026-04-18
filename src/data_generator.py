import pandas as pd
import numpy as np

def generate_data():
    np.random.seed(42)

    dates = pd.date_range(start="2022-01-01", periods=365)
    sales = 50 + 10*np.sin(np.arange(365)/30) + np.random.normal(0,5,365)

    df = pd.DataFrame({
        "date": dates,
        "sales": sales.astype(int)
    })

    df.to_csv("data/raw/sales.csv", index=False)
    return df