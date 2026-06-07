# Smart Home Energy Prediction

## Project Overview
Predict household energy consumption using LSTM deep learning.

## Tech Stack
- Python
- TensorFlow / Keras
- FastAPI
- Streamlit
- PostgreSQL

## Features
- Energy consumption prediction
- REST API prediction service
- Interactive dashboard
- Model performance comparison

## Run Project
```bash
pip install -r requirements.txt
uvicorn src.api.app:app --reload
streamlit run streamlit_app/app.py