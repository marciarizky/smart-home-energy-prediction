from sklearn.preprocessing import MinMaxScaler

def scale_data(df):

    scaler = MinMaxScaler()

    scaled = scaler.fit_transform(df)

    return scaled, scaler