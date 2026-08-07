import streamlit as st
import pandas as pd
import joblib

# Load Model
model = joblib.load("model/model.pkl")

# Title
st.title("💼 Employee Salary Prediction")

st.write("Predict employee salary using Machine Learning.")

# Inputs
age = st.number_input(
    "Age",
    min_value=18,
    max_value=70,
    value=25
)

education = st.selectbox(
    "Education",
    ["High School", "Bachelors", "Masters", "PhD"]
)

experience = st.number_input(
    "Years of Experience",
    min_value=0,
    max_value=40,
    value=3
)

job_level = st.selectbox(
    "Job Level",
    ["Entry", "Mid", "Senior"]
)

# Predict
if st.button("Predict Salary"):

    # Employee Data
    input_data = pd.DataFrame({
        "Age": [age],
        "Education": [education],
        "Experience": [experience],
        "Job_Level": [job_level]
    })

    # Encoding
    input_data = pd.get_dummies(
        input_data,
        columns=["Education", "Job_Level"]
    )

    # Match Model Columns
    input_data = input_data.reindex(
        columns=model.feature_names_in_,
        fill_value=0
    )

    # Prediction
    prediction = model.predict(input_data)[0]

    st.success(
        f"Estimated Salary: Rs. {prediction:,.0f}"
    )