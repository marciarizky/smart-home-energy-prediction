import streamlit as st
import pandas as pd
import plotly.express as px

st.title("📊 Dashboard")

df = pd.read_csv(
    "../Smart_Home_Energy_Prediction/data/processed/cleaned_energy_data.csv"
)

st.subheader("Dataset Overview")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Total Records",
        len(df)
    )

with col2:
    st.metric(
        "Features",
        df.shape[1]
    )

with col3:
    st.metric(
        "Average Energy",
        round(df["Appliances"].mean(),2)
    )

st.divider()

st.subheader("Energy Consumption Distribution")

fig = px.histogram(
    df,
    x="Appliances",
    nbins=50
)

st.plotly_chart(
    fig,
    use_container_width=True
)

st.divider()

st.subheader("Energy Consumption Over Time")

df["date"] = pd.to_datetime(df["date"])

fig2 = px.line(
    df.head(1000),
    x="date",
    y="Appliances"
)

st.plotly_chart(
    fig2,
    use_container_width=True
)