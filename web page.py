import streamlit as st
import pandas as pd
import joblib

# Load model
model = joblib.load('model.pkl')

# Initialize session state
if 'logged_in' not in st.session_state:
    st.session_state['logged_in'] = False

if 'page' not in st.session_state:
    st.session_state['page'] = "login"


# --- Login Page ---
def login():
    st.title("Kidney Disease Prediction - Login")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        if username == "patient" and password == "1234":
            st.session_state.logged_in = True
            st.session_state.page = "patient"
            st.success("Login Successful")
        else:
            st.error("Invalid Credentials")


# --- Patient Info Page ---
def patient_info():
    st.header("Patient Information")

    name = st.text_input("Name")
    age = st.number_input("Age", 0, 120)
    gender = st.selectbox("Gender", ["Male", "Female", "Other"])

    if st.button("Continue to Prediction"):
        st.session_state.patient_data = {
            "name": name,
            "age": age,
            "gender": gender
        }
        st.session_state.page = "prediction"


# --- Prediction Page ---
def prediction_page():
    st.header("Kidney Disease Prediction")

    feature1 = st.number_input("Feature 1")
    feature2 = st.number_input("Feature 2")
    # Add all model features in correct order

    if st.button("Predict"):
        features = [[feature1, feature2]]
        result = model.predict(features)[0]

        st.session_state.prediction = result
        st.session_state.page = "result"


# --- Result Page ---
def result_page():
    st.header("Prediction Result")

    patient = st.session_state.get("patient_data", {})
    result = st.session_state.get("prediction", 0)

    st.write(f"Patient Name: {patient.get('name')}")
    st.write(f"Age: {patient.get('age')}")
    st.write(f"Gender: {patient.get('gender')}")

    if result == 1:
        st.error("⚠ Kidney Disease Detected")
    else:
        st.success("✅ No Kidney Disease")

    if st.button("Logout"):
        st.session_state.logged_in = False
        st.session_state.page = "login"


# --- Main Controller ---
def main():
    if not st.session_state.logged_in:
        login()
    else:
        if st.session_state.page == "patient":
            patient_info()
        elif st.session_state.page == "prediction":
            prediction_page()
        elif st.session_state.page == "result":
            result_page()


if __name__ == "__main__":
    main()