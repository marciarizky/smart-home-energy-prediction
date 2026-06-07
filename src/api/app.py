from fastapi import FastAPI
import pandas as pd
import numpy as np
import tensorflow as tf
import joblib

app = FastAPI(
    title="Smart Home Energy Prediction API"
)

# ==================================================
# LOAD MODEL
# ==================================================

model = tf.keras.models.load_model(
    "models/lstm_model.keras",
    compile=False
)

scaler = joblib.load(
    "models/scaler.pkl"
)

# ==================================================
# HOME
# ==================================================

@app.get("/")
def home():

    return {
        "message": "Smart Home Energy Prediction API"
    }

# ==================================================
# PREDICT
# ==================================================

@app.post("/predict")
def predict():

    df = pd.read_csv(
        "data/processed/cleaned_energy_data.csv"
    )

    df["date"] = pd.to_datetime(
        df["date"]
    )

    # Time Features
    df["hour"] = df["date"].dt.hour
    df["day"] = df["date"].dt.day
    df["month"] = df["date"].dt.month
    df["weekday"] = df["date"].dt.weekday

    df["weekend"] = (
        df["weekday"] >= 5
    ).astype(int)

    # Lag Features
    df["lag_1"] = df["Appliances"].shift(1)
    df["lag_24"] = df["Appliances"].shift(24)

    # Rolling Features
    df["rolling_mean_24"] = (
        df["Appliances"]
        .rolling(24)
        .mean()
    )

    df["rolling_std_24"] = (
        df["Appliances"]
        .rolling(24)
        .std()
    )

    df.dropna(inplace=True)

    df = df.drop(
        columns=["date"]
    )

    features = [
        'lights','T1','RH_1','T2','RH_2',
        'T3','RH_3','T4','RH_4','T5','RH_5',
        'T6','RH_6','T7','RH_7','T8','RH_8',
        'T9','RH_9','T_out','Press_mm_hg',
        'RH_out','Windspeed','Visibility',
        'Tdewpoint','rv1','rv2',
        'hour','day','month',
        'weekday','weekend',
        'lag_1','lag_24',
        'rolling_mean_24',
        'rolling_std_24'
    ]

    last_24 = df[features].tail(24)

    scaled = scaler.transform(
        last_24
    )

    X = np.array(
        [scaled]
    )

    prediction = model.predict(
        X,
        verbose=0
    )

    pred = float(
        prediction[0][0]
    )

    return {
        "predicted_energy": round(pred, 2)
    }