import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import pickle
from pathlib import Path

# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="Model Performance",
    page_icon="📈",
    layout="wide"
)

st.title("📈 Model Performance Comparison")

st.markdown("""
Evaluasi performa 3 model Deep Learning untuk prediksi konsumsi energi rumah pintar.
""")

st.divider()

# =====================================================
# LOAD HISTORIES
# =====================================================

BASE_DIR = Path(__file__).resolve().parents[2]

history_paths = {
    "Model 1": BASE_DIR / "models" / "history_1.pkl",
    "Model 2": BASE_DIR / "models" / "history_2.pkl",
    "Model 3": BASE_DIR / "models" / "history_3.pkl"
}

histories = {}

for name, path in history_paths.items():
    try:
        with open(path, "rb") as f:
            histories[name] = pickle.load(f)
    except Exception as e:
        st.error(f"Gagal load {name}: {e}")
        st.stop()

st.success("Semua history model berhasil dimuat.")

# =====================================================
# SUMMARY TABLE
# =====================================================

st.header("📊 Model Comparison Summary")

summary_data = []

for name, h in histories.items():
    summary_data.append({
        "Model": name,
        "Final Train Loss": h["loss"][-1],
        "Final Val Loss": h["val_loss"][-1],
        "Best Val Loss": min(h["val_loss"]),
        "Epochs": len(h["loss"])
    })

df_summary = pd.DataFrame(summary_data)

st.dataframe(df_summary, use_container_width=True)

# =====================================================
# BEST MODEL DETECTION
# =====================================================

best_model = min(summary_data, key=lambda x: x["Best Val Loss"])

st.success(
    f"🏆 Best Model: {best_model['Model']} "
    f"(Best Val Loss: {best_model['Best Val Loss']:.4f})"
)

# =====================================================
# LOSS CURVE COMPARISON
# =====================================================

st.header("📉 Validation Loss Comparison")

fig, ax = plt.subplots(figsize=(10, 6))

for name, h in histories.items():
    ax.plot(h["val_loss"], label=name)

ax.set_title("Validation Loss Across Models")
ax.set_xlabel("Epoch")
ax.set_ylabel("Loss")
ax.legend()
ax.grid(True)

st.pyplot(fig)

# =====================================================
# DETAIL PER MODEL
# =====================================================

st.header("📋 Detail Per Model")

selected_model = st.selectbox(
    "Pilih model untuk detail:",
    list(histories.keys())
)

h = histories[selected_model]

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Final Train Loss", f"{h['loss'][-1]:.4f}")

with col2:
    st.metric("Final Val Loss", f"{h['val_loss'][-1]:.4f}")

with col3:
    st.metric("Best Val Loss", f"{min(h['val_loss']):.4f}")

fig2, ax2 = plt.subplots(figsize=(10, 4))

ax2.plot(h["loss"], label="Train Loss")
ax2.plot(h["val_loss"], label="Val Loss")

ax2.set_title(f"Training Curve - {selected_model}")
ax2.set_xlabel("Epoch")
ax2.set_ylabel("Loss")
ax2.legend()
ax2.grid(True)

st.pyplot(fig2)

# =====================================================
# INTERPRETATION
# =====================================================

st.header("🧠 Model Interpretation")

gap = abs(
    best_model["Best Val Loss"] - best_model["Final Train Loss"]
)

if gap < 0.05:
    st.success("Model menunjukkan generalisasi yang sangat baik.")
elif gap < 0.20:
    st.warning("Model cukup baik, sedikit indikasi overfitting.")
else:
    st.error("Model mengalami overfitting, perlu regularisasi.")

# =====================================================
# FOOTER
# =====================================================

st.divider()

st.caption("Smart Home Energy Prediction | Model Performance Dashboard")