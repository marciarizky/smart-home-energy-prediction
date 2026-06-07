from sklearn.model_selection import train_test_split

def split_data(df):

    train, temp = train_test_split(
        df,
        test_size=0.3,
        shuffle=False
    )

    val, test = train_test_split(
        temp,
        test_size=0.5,
        shuffle=False
    )

    return train, val, test