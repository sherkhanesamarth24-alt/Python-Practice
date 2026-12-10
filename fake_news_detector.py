
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score, classification_report

# Sample dataset
data = {
    "text": [
        "Scientists discover a new planet",
        "Government announces new education policy",
        "Research confirms climate change effects",
        "New technology improves medical diagnosis",
        "Official report releases economic data",
        "Experts publish new scientific findings",

        "Aliens secretly control the government",
        "Miracle drink cures every disease instantly",
        "Celebrity becomes invisible overnight",
        "Secret formula guarantees unlimited money",
        "Fake scientist claims humans can fly",
        "Unknown source announces imaginary discovery"
    ],
    "label": [
        0, 0, 0, 0, 0, 0,
        1, 1, 1, 1, 1, 1
    ]
}

df = pd.DataFrame(data)

# Split features and labels
X_train, X_test, y_train, y_test = train_test_split(
    df["text"],
    df["label"],
    test_size=0.25,
    random_state=42,
    stratify=df["label"]
)

# Create ML pipeline
model = Pipeline([
    ("tfidf", TfidfVectorizer(
        stop_words="english",
        ngram_range=(1, 2)
    )),
    ("classifier", LogisticRegression())
])

# Train model
model.fit(X_train, y_train)

# Evaluate model
predictions = model.predict(X_test)

print("Accuracy:", accuracy_score(y_test, predictions))
print("\nClassification Report:")
print(classification_report(
    y_test, predictions, zero_division=0
))

# Test custom news
print("\n===== FAKE NEWS DETECTOR =====")

news = input("Enter news headline: ")

prediction = model.predict([news])[0]
probability = model.predict_proba([news]).max()

if prediction == 1:
    print("Prediction: Potentially Fake")
else:
    print("Prediction: Potentially Real")

print("Model confidence:", round(probability * 100, 2), "%")

