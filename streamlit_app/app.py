import streamlit as st

# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="Smart Home Energy Prediction",
    page_icon="🏠",
    layout="wide"
)

# =====================================================
# TITLE
# =====================================================

st.title("🏠 Smart Home Energy Prediction")

st.markdown(
"""
### Final Project Data Science & AI Machine Learning

Proyek ini bertujuan untuk memprediksi konsumsi energi rumah tangga menggunakan model Deep Learning (LSTM).

Dataset yang digunakan:

- UCI Appliances Energy Prediction Dataset
- IoT Smart Home Environment

Model yang digunakan:

- LSTM (Long Short-Term Memory)

Teknologi yang digunakan:

- Python
- TensorFlow / Keras
- PostgreSQL
- FastAPI
- Streamlit
"""
)

# =====================================================
# PROJECT OVERVIEW
# =====================================================

st.header("📌 Project Overview")

st.write(
"""
Konsumsi energi rumah tangga merupakan salah satu faktor penting dalam efisiensi penggunaan listrik.

Melalui data sensor IoT yang dipasang pada berbagai ruangan rumah, model Deep Learning dapat mempelajari pola konsumsi energi dan melakukan prediksi penggunaan energi di masa mendatang.

Hasil prediksi ini dapat membantu:

- Monitoring penggunaan energi
- Efisiensi konsumsi listrik
- Smart Home Automation
- Penghematan biaya listrik
"""
)

# =====================================================
# BUSINESS PROBLEM
# =====================================================

st.header("🎯 Business Problem")

st.info(
"""
Bagaimana memprediksi konsumsi energi peralatan rumah tangga (Appliances Energy Consumption)
berdasarkan data sensor suhu, kelembapan, cuaca, dan kondisi lingkungan rumah?
"""
)

# =====================================================
# MODEL INFORMATION
# =====================================================

st.header("🤖 Model Information")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Model",
        "LSTM"
    )

with col2:
    st.metric(
        "Dataset",
        "19,735 Rows"
    )

with col3:
    st.metric(
        "Target",
        "Appliances"
    )

# =====================================================
# NAVIGATION
# =====================================================

st.header("📂 Navigation")

st.success(
"""
Gunakan menu di sidebar untuk mengakses:

1. Dashboard
2. Predict
3. Model Performance
"""
)

# =====================================================
# FOOTER
# =====================================================

st.markdown("---")

st.caption(
"""
Smart Home Energy Prediction
Final Project Data Science & AI Machine Learning
"""
)