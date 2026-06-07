from build_model import build_model

model = build_model(
    (
        X_train.shape[1],
        X_train.shape[2]
    )
)

history = model.fit(
    X_train,
    y_train,
    validation_data=(X_val, y_val),
    epochs=50,
    batch_size=32
)