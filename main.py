from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import numpy as np

model = joblib.load("student_model.pkl")

app = FastAPI()

class StudentData(BaseModel):
    Study_Hours: float
    Attendance: float
    Previous_Marks: float
    Assignment_Score: float

@app.post("/predict")
def predict(data: StudentData):
    input_data = np.array([[ 
        data.Study_Hours,
        data.Attendance,
        data.Previous_Marks,
        data.Assignment_Score
    ]])
    
    prediction = model.predict(input_data)[0]
    probability = model.predict_proba(input_data)[0][1]

    return {
        "Prediction": int(prediction),
        "Risk_Probability": float(probability)
    }