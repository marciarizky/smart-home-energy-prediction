import numpy as np

def create_sequences(
    X,
    y,
    sequence_length=24
):

    X_seq = []
    y_seq = []

    for i in range(
        len(X)-sequence_length
    ):

        X_seq.append(
            X[i:i+sequence_length]
        )

        y_seq.append(
            y[i+sequence_length]
        )

    return (
        np.array(X_seq),
        np.array(y_seq)
    )