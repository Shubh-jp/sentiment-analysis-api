import pandas as pd
from src.preprocessing import clean_text

# Load dataset
print("Loading IMDb dataset...")

df = pd.read_csv("data/raw/IMDB Dataset.csv")

# Convert sentiment labels into numerical values
df["sentiment"] = df["sentiment"].map({
    "positive": 1,
    "negative": 0
})

# Apply text preprocessing
print("Preprocessing reviews...")

df["cleaned_review"] = df["review"].apply(clean_text)

# Save processed dataset
df.to_csv("data/processed/IMDB_cleaned.csv", index=False)

print("\nPreprocessing completed successfully!")

print("Total reviews:", len(df))
print("\nDataset preview:")
print(df[["cleaned_review", "sentiment"]].head())

print("\nSentiment distribution:")
print(df["sentiment"].value_counts())