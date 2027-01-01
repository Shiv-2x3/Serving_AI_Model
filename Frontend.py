import os

import requests
import streamlit as st

API_URL = os.getenv("PREDICTION_API_URL", "http://127.0.0.1:8000/predict")

st.set_page_config(page_title="Insurance prediction")
st.title("Insurance prediction")
st.markdown("Enter your details below")

age = st.number_input("Age", min_value=1, max_value=110, value=30)
weight = st.number_input("Weight (kg)", min_value=1.0, value=65.0)
height = st.number_input("Height (m)", min_value=0.5, max_value=2.49, value=1.7)
income_lpa = st.number_input("Annual income (LPA)", min_value=0.1, value=10.0)
smoker = st.selectbox(
    "Are you a smoker?",
    options=[False, True],
    format_func=lambda value: "Yes" if value else "No",
)
city = st.text_input("City", value="Mumbai")
occupation = st.selectbox(
    "Occupation",
    ['retired', 'freelancer', 'student', 'government_job', 'business_owner', 'unemployed', 'private_job']
)

if st.button("Predict premium category"):
    input_data = {
        "age": age,
        "weight": weight,
        "height": height,
        "income_lpa": income_lpa,
        "smoker": smoker,
        "city": city,
        "occupation": occupation,
    }

    try:
        response = requests.post(API_URL, json=input_data, timeout=10)
        response.raise_for_status()
        result = response.json()
    except requests.exceptions.ConnectionError:
        st.error(f"Could not connect to the prediction API at {API_URL}.")
    except requests.exceptions.Timeout:
        st.error("The prediction API took too long to respond. Please try again.")
    except requests.exceptions.HTTPError:
        st.error(f"Prediction API returned HTTP {response.status_code}.")
        st.code(response.text)
    except requests.exceptions.JSONDecodeError:
        st.error("The prediction API returned an invalid JSON response.")
    else:
        prediction = result.get("predicted_category")
        if prediction is None:
            st.error("The prediction API response is missing 'predicted_category'.")
            st.json(result)
        else:
            st.success(f"Predicted insurance premium category: **{prediction}**")