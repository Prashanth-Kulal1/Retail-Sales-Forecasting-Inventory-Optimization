def create_features(df):
    df['month'] = df['date'].dt.month
    df['day'] = df['date'].dt.day
    df['lag_1'] = df['sales'].shift(1)
    df.dropna(inplace=True)
    return df