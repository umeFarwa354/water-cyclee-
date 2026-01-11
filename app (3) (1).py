import streamlit as st
import joblib

model = joblib.load("water_cycle_model.pkl")

st.title("🌍 Water Cycle ML Predictor")

temperature = st.number_input("Temperature (°C)", value=25)
humidity = st.number_input("Humidity (%)", value=80)
pressure = st.number_input("Pressure (hPa)", value=1000)

if st.button("Predict"):
    prediction = model.predict([[temperature, humidity, pressure]])
    st.success(f"Predicted Stage: {prediction[0]}")
