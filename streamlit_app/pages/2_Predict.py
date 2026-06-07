import streamlit as st
import requests

# =========================
# CONFIG
# =========================
API_URL = "http://127.0.0.1:8000/predict"

# =========================
# PAGE CONFIG
# =========================
st.set_page_config(
    page_title="Energy Prediction",
    page_icon="🔮",
    layout="centered"
)

st.title("🔮 Smart Home Energy Prediction")
st.write(
    "Model LSTM digunakan untuk memprediksi konsumsi energi rumah pintar berdasarkan data historis sensor."
)

st.divider()

# =========================
# BUTTON TRIGGER
# =========================
if st.button("🔮 Predict Energy Usage"):

    try:
        # =========================
        # CALL FASTAPI
        # =========================
        response = requests.post(API_URL, timeout=10)

        # kalau API error (404 / 500 / dll)
        if response.status_code != 200:
            st.error(f"API Error (Status {response.status_code})")
            st.json(response.text)
            st.stop()

        result = response.json()

        prediction = result.get("predicted_energy", None)

        if prediction is None:
            st.error("Response tidak mengandung 'predicted_energy'")
            st.json(result)
            st.stop()

        # =========================
        # OUTPUT SECTION
        # =========================
        st.success("Prediction Success!")

        st.metric(
            label="Predicted Energy Consumption",
            value=f"{prediction:.2f} Wh"
        )

        # =========================
        # INTERPRETATION
        # =========================
        st.subheader("📊 Interpretation")

        if prediction < 100:
            st.success("Low energy usage → Rumah dalam kondisi efisien ⚡")
            st.write("Penggunaan listrik tergolong rendah dan stabil.")

        elif prediction < 200:
            st.warning("Medium energy usage → Perlu monitoring ⚠️")
            st.write("Beberapa perangkat mungkin sedang aktif bersamaan.")

        else:
            st.error("High energy usage → Konsumsi tinggi 🔥")
            st.write("Periksa penggunaan alat listrik untuk mengurangi konsumsi.")

        # =========================
        # INSIGHT SECTION
        # =========================
        st.subheader("💡 Insight")

        st.info(
            """
            Model ini menggunakan data historis sensor smart home untuk memprediksi konsumsi energi.
            
            Hasil prediksi dapat digunakan untuk:
            - Monitoring penggunaan listrik rumah
            - Analisis pola konsumsi energi
            - Dasar sistem otomasi smart home
            """
        )

    except requests.exceptions.ConnectionError:
        st.error("❌ Tidak dapat terhubung ke FastAPI")
        st.warning("Pastikan server berjalan di: http://127.0.0.1:8000")

    except Exception as e:
        st.error("Terjadi error pada sistem")
        st.exception(e)