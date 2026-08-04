from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import joblib
import pandas as pd
import numpy as np
import os

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # React runs here by default with Vite
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

model = joblib.load('model.pkl')
vectorizer = joblib.load('vectorizer.pkl')

class inputdetails(BaseModel):
    review: str

@app.post("/predict")
async def predict(request: inputdetails):
    X = vectorizer.transform([request.review])   
    predicted_review = model.predict(X)[0]

    sentiment = "positive" if predicted_review == 1 else "negative"

    return{
        "prediction": sentiment
    }

