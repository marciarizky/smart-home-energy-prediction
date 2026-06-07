def create_lag_features(df):

    df['lag_1'] = df['Appliances'].shift(1)

    df['lag_2'] = df['Appliances'].shift(2)

    df['rolling_mean'] = (
        df['Appliances']
        .rolling(3)
        .mean()
    )

    return df