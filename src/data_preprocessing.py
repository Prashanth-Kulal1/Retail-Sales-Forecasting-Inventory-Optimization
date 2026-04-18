import pandas as pd

def load_data(path):
    return pd.read_csv(path)

def clean_data(df):
    df['date'] = pd.to_datetime(df['date'])
    df.dropna(inplace=True)
    return df