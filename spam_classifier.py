
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, classification_report

# Sample dataset for learning
data = {
    "message": [
        "Win a free prize now",
        "Claim your free reward",
        "Congratulations you won money",
        "Get a free gift today",
        "Limited offer click now",
        "Meeting is scheduled for tomorrow",
        "Please send me the project report",
        "Are you coming to college today",
        "Let's study Python together",
        "Your assignment is due tomorrow",
        "Free cash reward waiting for you",
        "Click here to claim your prize",
        "Please call me when you are free",
        "The lecture starts at ten",
        "I will share the notes today",
        "You have won a special offer"
    ],
    "label": [
        "Spam", "Spam", "Spam", "Spam",
        "Spam", "Not Spam", "Not Spam",
        "Not Spam", "Not Spam", "Not Spam",
        "Spam", "Spam", "Not Spam", "Not Spam",
        "Not Spam", "Spam"
    ]
}

df = pd.DataFrame(data)

# Convert text into numerical features
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(df["message"])
y = df["label"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42,
    stratify=y
)

# Train model
model = MultinomialNB()
model.fit(X_train, y_train)

# Evaluate model
predictions = model.predict(X_test)

print("Accuracy:", accuracy_score(y_test, predictions))
print(classification_report(y_test, predictions, zero_division=0))

# Test custom messages
print("\n--- Spam Detector ---")

while True:
    message = input("\nEnter a message (or 'exit'): ")

    if message.lower() == "exit":
        print("Program closed.")
        break

    transformed = vectorizer.transform([message])
    result = model.predict(transformed)[0]

    print("Prediction:", result)
