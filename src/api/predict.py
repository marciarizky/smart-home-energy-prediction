import joblib
import tensorflow as tf

model = tf.keras.models.load_model(
    '../../models/lstm_model.keras',
    compile=False
)