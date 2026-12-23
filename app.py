import streamlit as st
import pandas as pd
import joblib

st.set_page_config(page_title="Smart Crop Recommendation", page_icon="🌱")
st.title("🌱 Smart Crop Recommendation System")
st.write("Enter soil and weather conditions to find the best crop to grow (Built for Farmers in South Punjab & Dera Ghazi Khan).")

model = joblib.load('crop_recommendation_model.pkl')

col1, col2 = st.columns(2)
with col1:
    N = st.number_input("Nitrogen (N)", min_value=0, max_value=140, value=90)
    P = st.number_input("Phosphorus (P)", min_value=5, max_value=145, value=42)
    K = st.number_input("Potassium (K)", min_value=5, max_value=205, value=43)
    ph = st.number_input("Soil pH", min_value=3.5, max_value=10.0, value=6.8)

with col2:
    temperature = st.number_input("Temperature (°C)", min_value=8.0, max_value=45.0, value=32.0)
    humidity = st.number_input("Humidity (%)", min_value=14.0, max_value=100.0, value=55.0)
    rainfall = st.number_input("Rainfall (mm)", min_value=20.0, max_value=300.0, value=45.0)

if st.button("Predict Best Crop"):
    input_data = pd.DataFrame([[N, P, K, temperature, humidity, ph, rainfall]],
                              columns=['N', 'P', 'K', 'temperature', 'humidity', 'ph', 'rainfall'])
    prediction = model.predict(input_data)[0]
    st.success(f"Recommended Crop: *{prediction.upper()}*")
