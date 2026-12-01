import pandas as pd
import matplotlib.pyplot as plt
import os

# Load dataset
df = pd.read_csv("data/raw/IMDB Dataset.csv")

# Create output directory
os.makedirs("outputs/plots", exist_ok=True)

# -----------------------------
# Graph 1: Sentiment Distribution
# -----------------------------

sentiment_counts = df["sentiment"].value_counts()

plt.figure(figsize=(8, 5))
sentiment_counts.plot(kind="bar")

plt.title("Sentiment Distribution in IMDb Dataset")
plt.xlabel("Sentiment")
plt.ylabel("Number of Reviews")
plt.xticks(rotation=0)

plt.tight_layout()
plt.savefig("outputs/plots/sentiment_distribution.png")
plt.close()

# -----------------------------
# Graph 2: Review Length Distribution
# -----------------------------

df["review_length"] = df["review"].apply(len)

plt.figure(figsize=(8, 5))
plt.hist(df["review_length"], bins=50)

plt.title("Distribution of Review Lengths")
plt.xlabel("Review Length (Characters)")
plt.ylabel("Frequency")

plt.tight_layout()
plt.savefig("outputs/plots/review_length_distribution.png")
plt.close()

print("EDA graphs saved successfully!")