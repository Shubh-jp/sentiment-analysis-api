from src.preprocessing import clean_text

# Sample reviews
reviews = [
    "This movie was AMAZING!!! I really loved it.",
    "The acting was terrible and the story was boring.",
    "This film was not good at all!!!",
    "I never liked this movie.",
    "No one can say this movie was bad."
]

print("\nORIGINAL REVIEWS AND CLEANED REVIEWS\n")

for review in reviews:
    cleaned = clean_text(review)

    print("Original:", review)
    print("Cleaned :", cleaned)
    print("-" * 60)