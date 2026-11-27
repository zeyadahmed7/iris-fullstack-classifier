
import os
import requests
import streamlit as st

API_URL = os.getenv("API_URL", "http://api:8000")

st.set_page_config(
    page_title="Iris Flower Classifier",
    page_icon="🌸",
    layout="centered"
)

st.title("🌸 Iris Flower Classifier")
st.write("Enter the flower measurements in centimetres.")

with st.form("prediction_form"):
    col1, col2 = st.columns(2)

    with col1:
        sepal_length = st.number_input(
            "Sepal Length (cm)", min_value=0.0, value=5.1, step=0.1
        )
        petal_length = st.number_input(
            "Petal Length (cm)", min_value=0.0, value=1.4, step=0.1
        )

    with col2:
        sepal_width = st.number_input(
            "Sepal Width (cm)", min_value=0.0, value=3.5, step=0.1
        )
        petal_width = st.number_input(
            "Petal Width (cm)", min_value=0.0, value=0.2, step=0.1
        )

    submitted = st.form_submit_button("Predict Species")

if submitted:
    payload = {
        "feature_array": [
            sepal_length,
            sepal_width,
            petal_length,
            petal_width
        ]
    }

    try:
        response = requests.post(
            f"{API_URL}/predict",
            json=payload,
            timeout=15
        )
        response.raise_for_status()

        result = response.json()["prediction"]
        species = result["class_name"].capitalize()

        st.success(f"Predicted Species: {species}")
        st.write(f"Class ID: {result['class_id']}")

    except requests.exceptions.RequestException as error:
        st.error(f"Could not connect to the API: {error}")
    except (KeyError, ValueError) as error:
        st.error(f"Unexpected API response: {error}")
