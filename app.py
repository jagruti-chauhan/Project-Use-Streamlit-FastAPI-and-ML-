import streamlit as st
import requests

st.title("Student Risk Prediction")

study_hours = st.number_input("Study Hours")
attendance = st.number_input("Attendance")
previous_marks = st.number_input("Previous Marks")
assignment_score = st.number_input("Assignment Score")

if st.button("Predict"):
    url = "http://127.0.0.1:8000/predict"
    
    data = {
        "Study_Hours": study_hours,
        "Attendance": attendance,
        "Previous_Marks": previous_marks,
        "Assignment_Score": assignment_score
    }
    
    response = requests.post(url, json=data)
    result = response.json()
    
    st.write("Prediction:", result["Prediction"])
    st.write("Risk Probability:", result["Risk_Probability"])