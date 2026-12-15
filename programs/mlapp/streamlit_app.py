"""Streamlit frontend for the diabetes classification FastAPI service."""

import requests
import streamlit as st


st.set_page_config(page_title="Diabetes Classification")
st.title("Diabetes Classification")
st.caption("Educational example using a model trained on the Pima Indians dataset.")
st.warning("This model is not a medical diagnostic tool.")

api_url = st.text_input(
    "FastAPI base URL",
    value="http://3.110.27.242:5000",
    help="Start the FastAPI service before requesting a prediction.",
).strip().rstrip("/")

with st.form("prediction_form"):
    left, right = st.columns(2)
    with left:
        pregnancies = st.number_input("Pregnancies", min_value=0, step=1, value=2)
        glucose = st.number_input("Glucose", min_value=0.0, value=120.0)
        blood_pressure = st.number_input(
            "Blood pressure", min_value=0.0, value=70.0
        )
        skin_thickness = st.number_input(
            "Skin thickness", min_value=0.0, value=25.0
        )
    with right:
        insulin = st.number_input("Insulin", min_value=0.0, value=80.0)
        bmi = st.number_input("BMI", min_value=0.0, value=28.5)
        diabetes_pedigree_function = st.number_input(
            "Diabetes pedigree function", min_value=0.0, value=0.5
        )
        age = st.number_input("Age", min_value=0, step=1, value=30)

    submitted = st.form_submit_button("Get prediction")

if submitted:
    if not api_url:
        st.error("Enter the FastAPI base URL.")
    else:
        payload = {
            "pregnancies": pregnancies,
            "glucose": glucose,
            "blood_pressure": blood_pressure,
            "skin_thickness": skin_thickness,
            "insulin": insulin,
            "bmi": bmi,
            "diabetes_pedigree_function": diabetes_pedigree_function,
            "age": age,
        }
        try:
            response = requests.post(
                f"{api_url}/predict",
                json=payload,
                timeout=10,
            )
        except requests.RequestException as exc:
            st.error(f"Could not connect to the FastAPI service: {exc}")
        else:
            try:
                result = response.json()
            except ValueError:
                st.error(
                    f"The API returned a non-JSON response "
                    f"(HTTP {response.status_code})."
                )
            else:
                if not response.ok:
                    detail = (
                        result.get("detail", result)
                        if isinstance(result, dict)
                        else result
                    )
                    st.error(f"API error (HTTP {response.status_code}): {detail}")
                elif not isinstance(result, dict) or not {
                    "outcome",
                    "diabetes_probability",
                }.issubset(result):
                    st.error("The API response is missing prediction fields.")
                else:
                    st.subheader("Model result")
                    st.metric(
                        "Predicted outcome",
                        result["outcome"].replace("_", " ").title(),
                    )
                    st.metric(
                        "Estimated diabetes probability",
                        f"{result['diabetes_probability']:.1%}",
                    )
                    st.caption(result.get("note", "Not a medical diagnosis."))
