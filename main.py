from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import numpy as np

app = FastAPI()

# Load model once at startup
model = joblib.load("model.joblib")

# Input schema
class Features(BaseModel):
    features: list[float]

@app.get("/")
def root():
    return {"message": "ML API is running"}

@app.post("/predict")
def predict(data: Features):
    features = np.array(data.features).reshape(1, -1)
    prediction = model.predict(features)
    return {"prediction": int(prediction[0])}