import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib

# Dummy example dataset
data = {
    "Study_Hours": [2, 5, 7, 1, 6],
    "Attendance": [60, 85, 90, 50, 88],
    "Previous_Marks": [40, 75, 85, 35, 80],
    "Assignment_Score": [45, 80, 90, 30, 85],
    "Result": [1, 0, 0, 1, 0]
}

df=pd.DataFrame(data)

X=df.drop("Result",axis=1)
y=df["Result"]

model=RandomForestClassifier()
model.fit(X,y)

joblib.dump(model,"student_model.pkl")
print("Model Saved!")