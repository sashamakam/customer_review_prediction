from pathlib import Path

import joblib
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from preprocessing import clean_text

app = FastAPI(title="Movie Review Sentiment")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)

ROOT = Path(__file__).resolve().parent
model = joblib.load(ROOT / "model.pkl")
vectorizer = joblib.load(ROOT / "vectorizer.pkl")


class Review(BaseModel):
    review: str = Field(min_length=1, max_length=20_000)


@app.post("/predict")
def predict(request: Review):
    text = clean_text(request.review)
    if not text:
        raise HTTPException(422, "Enter review text containing English letters.")
    features = vectorizer.transform([text])
    if features.nnz == 0:
        raise HTTPException(422, "Use more descriptive words from a movie review.")
    label = model.predict(features)[0]
    return {"prediction": "positive" if label == 1 else "negative"}
