import pickle
import re


# ---------------------------------------------
# LOAD TRAINED MODEL
# ---------------------------------------------

with open("model/fake_news_model.pkl", "rb") as file:
    model = pickle.load(file)


# ---------------------------------------------
# LOAD TF-IDF VECTORIZER
# ---------------------------------------------

with open("model/vectorizer.pkl", "rb") as file:
    vectorizer = pickle.load(file)


# ---------------------------------------------
# TEXT CLEANING
# ---------------------------------------------

def clean_text(text):
    text = text.lower()
    text = re.sub(r"[^a-zA-Z\s]", "", text)
    text = re.sub(r"\s+", " ", text)

    return text.strip()


# ---------------------------------------------
# ML PREDICTION FUNCTION
# ---------------------------------------------

def predict_news(news):
    """
    Predict whether the news is real or fake.

    Returns:
        result
        confidence
    """

    # Clean the news
    cleaned_news = clean_text(news)

    # Convert text into TF-IDF features
    news_tfidf = vectorizer.transform([cleaned_news])

    # Make prediction
    prediction = model.predict(news_tfidf)[0]

    # Get probability
    probability = model.predict_proba(news_tfidf)[0]

    # Highest probability
    confidence = max(probability) * 100

    # Convert prediction into readable result
    if prediction == 0:
        result = "FAKE NEWS ❌"
    else:
        result = "REAL NEWS ✅"

    return result, round(confidence, 2)


# ---------------------------------------------
# TEST WHEN RUNNING DIRECTLY
# ---------------------------------------------

if __name__ == "__main__":

    news = input("\nEnter the news article: ")

    result, confidence = predict_news(news)

    print("\n-----------------------------")
    print("Prediction:", result)
    print(f"Confidence: {confidence:.2f}%")
    print("-----------------------------")