import pandas as pd
import re
import os
import pickle

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report


# Load datasets
fake = pd.read_csv("dataset/Fake.csv")
true = pd.read_csv("dataset/True.csv")

# Add labels
fake["label"] = 0
true["label"] = 1

# Combine datasets
data = pd.concat([fake, true], ignore_index=True)

# Fill missing values
data["title"] = data["title"].fillna("")
data["text"] = data["text"].fillna("")

# Combine title and text
data["content"] = data["title"] + " " + data["text"]


# Clean text
def clean_text(text):
    text = text.lower()
    text = re.sub(r"[^a-zA-Z\s]", "", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()


data["content"] = data["content"].apply(clean_text)


# Features and labels
X = data["content"]
y = data["label"]


# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)


# TF-IDF
vectorizer = TfidfVectorizer(
    stop_words="english",
    max_df=0.7
)

X_train_tfidf = vectorizer.fit_transform(X_train)
X_test_tfidf = vectorizer.transform(X_test)


# Train model
model = LogisticRegression(max_iter=1000)
model.fit(X_train_tfidf, y_train)


# Test model
y_pred = model.predict(X_test_tfidf)

accuracy = accuracy_score(y_test, y_pred)

print("Model Accuracy:", accuracy)
print()
print(classification_report(y_test, y_pred))


# Create model folder
os.makedirs("model", exist_ok=True)


# Save model
with open("model/fake_news_model.pkl", "wb") as file:
    pickle.dump(model, file)


# Save vectorizer
with open("model/vectorizer.pkl", "wb") as file:
    pickle.dump(vectorizer, file)


print("================================")
print("Model saved successfully!")
print("fake_news_model.pkl created")
print("vectorizer.pkl created")
print("================================")