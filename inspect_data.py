import pandas as pd

# Load dataset
df = pd.read_csv("data/raw/IMDB Dataset.csv")

# Display first 5 rows
print("\n--- First 5 Rows ---")
print(df.head())

# Display dataset shape
print("\n--- Dataset Shape ---")
print(df.shape)

# Display column names
print("\n--- Column Names ---")
print(df.columns)

# Display dataset information
print("\n--- Dataset Info ---")
print(df.info())

# Check missing values
print("\n--- Missing Values ---")
print(df.isnull().sum())

# Check sentiment distribution
print("\n--- Sentiment Distribution ---")
print(df["sentiment"].value_counts())

# Sentiment distribution in percentage
print("\n--- Sentiment Percentage ---")
sentiment_percentage = df["sentiment"].value_counts(normalize=True) * 100
print(sentiment_percentage)

# Calculate review length
df["review_length"] = df["review"].apply(len)

print("\n--- Review Length Statistics ---")
print(df["review_length"].describe())

# Shortest review
shortest_review = df.loc[df["review_length"].idxmin()]

print("\n--- Shortest Review ---")
print(shortest_review["review"])
print("Sentiment:", shortest_review["sentiment"])

# Longest review
longest_review = df.loc[df["review_length"].idxmax()]

print("\n--- Longest Review ---")
print(longest_review["review"])
print("Sentiment:", longest_review["sentiment"])