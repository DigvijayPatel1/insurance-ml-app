import streamlit as st
import requests

API_URL = "http://localhost:8000/predict"

st.title("Insurance Premium Prediction")
st.markdown("Enter your details to predict your insurance premium.")

#input fields
age = st.number_input("Age", min_value=0, max_value=120, value=30)
weight = st.number_input("Weight (kg)", min_value=0.0, value=70.0)
height = st.number_input("Height (m)", min_value=0.0, value=2.0)
income_lpa = st.number_input("Income (LPA)", min_value=0.0, value=5.0)
smoker = st.selectbox("Smoker", options=[True, False])
city = st.text_input("City of Residence", value="Mumbai")
occupation = st.selectbox("Occupation", options=['retired', 'freelancer', 'student', 'government_job',
       'business_owner', 'unemployed', 'private_job'])

if st.button("Predict Premium"):
    user_data = {
        "age": age,
        "weight": weight,
        "height": height,
        "income_lpa": income_lpa,
        "smoker": smoker,
        "city": city,
        "occupation": occupation
    }

    try:
        response = requests.post(API_URL, json=user_data)
        result = response.json()

        if response.status_code == 200:
            prediction = result["predicted_premium"]
            st.success(f"Predicted Insurance Premium Category: **{prediction}**")

        else:
            st.error(f"API Error: {response.status_code}")
            st.write(result)

    except requests.exceptions.RequestException as e:
        st.error(f"Error: {e}")
