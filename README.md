# 📰 Fake News Detector — Web Application

A web-based **Fake News Detection System** that uses **Machine Learning and real-time web verification** to analyze news claims and determine whether they are likely real, suspicious, or need further verification.

---

## How It Works

```text
User enters a news claim
        ↓
News is sent to Flask backend
        ↓
Machine Learning Model analyzes the claim
        ↓
Real-time web sources are searched
        ↓
Sources are compared with the claim
        ↓
Evidence is analyzed
        ↓
Final verdict is generated
        ↓
Result + Evidence + Sources displayed
```

---

## Features

### 🤖 Machine Learning Detection

- Uses a trained Machine Learning model to analyze news text
- Uses TF-IDF text vectorization
- Predicts whether a news claim is likely fake or real
- Provides a confidence score internally

### 🌐 Real-Time Web Verification

- Searches current news sources related to the claim
- Compares the entered claim with available sources
- Identifies supporting and related sources
- Calculates an evidence score
- Uses multiple sources to improve verification

### ⚖️ Final Verdict

The system can provide results such as:

- **LIKELY REAL** — Strong supporting evidence was found
- **POSSIBLY REAL** — Some supporting evidence was found
- **SUSPICIOUS** — The claim appears suspicious
- **NEEDS VERIFICATION** — More evidence is required
- **UNCERTAIN** — There is not enough reliable evidence

### 📊 Evidence Analysis

The application displays:

- Evidence Score
- Supporting Sources
- Related Sources
- Unclear Sources
- Number of Sources Analyzed
- Source Reliability
- Source Similarity
- Evidence Classification

### 🔗 Source Verification

Each source displays:

- News title
- Source name
- Publication date
- Similarity score
- Reliability score
- Evidence type
- Link to read the original source

---

## Technologies Used

- **Python**
- **Flask**
- **Machine Learning**
- **Scikit-learn**
- **Pandas**
- **TF-IDF Vectorization**
- **HTML**
- **CSS**
- **JavaScript**
- **Real-Time Web Search**

---

## Project Structure

```text
fake-news-detector/
│
├── app.py
├── predict.py
├── train.py
├── web_verifier.py
├── test_web.py
│
├── dataset/
│   ├── Fake.csv
│   └── True.csv
│
├── model/
│   ├── fake_news_model.pkl
│   └── vectorizer.pkl
│
├── static/
│   ├── script.js
│   └── style.css
│
├── templates/
│   └── index.html
│
└── .gitignore
```

---

## Installation

### 1. Install Python

Make sure Python is installed on your computer.

Check the Python version:

```bash
python --version
```

### 2. Install Required Libraries

```bash
pip install flask pandas scikit-learn requests beautifulsoup4
```

---

## Running the Application

Open the project folder in VS Code.

Run:

```bash
python app.py
```

The Flask application will start at:

```text
http://127.0.0.1:5000
```

Open this address in your browser.

---

## Using the Application

1. Open the Fake News Detector in your browser
2. Enter a news claim or news article
3. Click **🔍 Verify News**
4. The application searches current sources
5. Evidence is analyzed
6. A final verdict is displayed
7. Review the supporting and related sources
8. Click **Read Source →** to view the original article

---

## Example

### Input

```text
Researchers developed a new battery that can charge in five minutes.
```

### Output

```text
Final Verdict

LIKELY REAL
```

The application also displays:

- Evidence Score
- Supporting Sources
- Related Sources
- Sources Analyzed
- Verification Status

---

## Machine Learning Model

The project uses the following Machine Learning pipeline:

```text
News Dataset
     ↓
Text Preprocessing
     ↓
TF-IDF Vectorization
     ↓
Model Training
     ↓
Trained Model
     ↓
News Prediction
```

The trained model and vectorizer are stored in the `model/` folder.

---

## Real-Time Verification

The system does not rely only on the Machine Learning prediction.

It also checks current web sources and evaluates:

- How closely sources match the claim
- Whether sources directly support the claim
- Source reliability
- Number of supporting sources
- Number of related sources
- Overall evidence score

This helps provide a more informative result than using Machine Learning alone.

---

## Important Note

The Fake News Detector provides an **automated assessment**, not a guaranteed determination of truth.

Users should review the provided sources and verify important information using trusted news organizations and official sources.

---

## Future Improvements

- Improve Machine Learning accuracy
- Add more reliable news sources
- Add source credibility ranking
- Support multiple languages
- Improve fake-news classification
- Add article URL verification
- Add explainable AI for predictions
- Add more advanced fact-checking techniques
