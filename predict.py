import joblib
from src.preprocessing import clean_text

# Load trained model
model = joblib.load("models/sentiment_model.pkl")

def predict_sentiment(review):

    # Preprocess input review
    cleaned_review = clean_text(review)

    # Predict sentiment
    prediction = model.predict([cleaned_review])[0]

    if prediction == 1:
        return "Positive"
    else:
        return "Negative"


# Test reviews
reviews = [
    "This movie was absolutely fantastic. I loved every moment!",
    "The movie was boring and the acting was terrible.",
    "I really enjoyed this film. It was amazing.",
    "I hated this movie. It was a complete waste of time.",
    "The story was not good and I will never watch it again."
]

print("\nSENTIMENT PREDICTIONS\n")

for review in reviews:

    result = predict_sentiment(review)

    print("Review:", review)
    print("Predicted Sentiment:", result)
    print("-" * 60)