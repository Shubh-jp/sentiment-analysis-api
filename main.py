from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import joblib
from src.preprocessing import clean_text

# Initialize FastAPI
app = FastAPI(
    title="Sentiment Analysis API",
    description="An NLP-based movie review sentiment prediction API",
    version="1.0"
)

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load trained ML model
model = joblib.load("models/sentiment_model.pkl")


# Request data structure
class ReviewRequest(BaseModel):
    review: str


# Home endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to Sentiment Analysis API",
        "status": "API is running"
    }


# Sentiment prediction endpoint
@app.post("/predict")
def predict_sentiment(data: ReviewRequest):

    cleaned_review = clean_text(data.review)

    prediction = model.predict([cleaned_review])[0]
    probabilities = model.predict_proba([cleaned_review])[0]
    confidence = round(max(probabilities) * 100, 2)

    if prediction == 1:
        sentiment = "Positive"
    else:
        sentiment = "Negative"

    return {
    "review": data.review,
    "sentiment": sentiment,
    "confidence": confidence
}

 