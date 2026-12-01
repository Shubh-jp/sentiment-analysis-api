import re
import nltk

from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

# Load English stopwords
STOP_WORDS = set(stopwords.words("english"))

# Preserve important negation words
NEGATION_WORDS = {"not", "no", "nor", "never"}

STOP_WORDS = STOP_WORDS - NEGATION_WORDS

def clean_text(text):

    # Convert text to lowercase
    text = text.lower()

    # Remove HTML tags
    text = re.sub(r"<.*?>", " ", text)

    # Remove URLs
    text = re.sub(r"http\S+|www\S+", " ", text)

    # Remove special characters and numbers
    text = re.sub(r"[^a-zA-Z\s]", " ", text)

    # Remove extra spaces
    text = re.sub(r"\s+", " ", text).strip()

    # Tokenization
    tokens = word_tokenize(text)

    # Remove stopwords
    tokens = [word for word in tokens if word not in STOP_WORDS]

    # Join tokens back into text
    cleaned_text = " ".join(tokens)

    return cleaned_text