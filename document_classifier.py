
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# Training dataset
documents = [
    "Python programming and software development",
    "Java coding and application development",
    "Machine learning and artificial intelligence",
    "Deep learning neural network models",
    "Football match and cricket tournament",
    "Basketball players and sports competition",
    "Stock market investment and banking",
    "Financial planning and business profits",
    "Python functions and programming concepts",
    "AI models and data science projects",
    "Cricket players and football teams",
    "Business finance and market investment"
]

categories = [
    "Technology", "Technology",
    "Technology", "Technology",
    "Sports", "Sports",
    "Finance", "Finance",
    "Technology", "Technology",
    "Sports", "Finance"
]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    documents,
    categories,
    test_size=0.25,
    random_state=42,
    stratify=categories
)

# Create ML pipeline
model = Pipeline([
    ("tfidf", TfidfVectorizer()),
    ("classifier", MultinomialNB())
])

# Train model
model.fit(X_train, y_train)

# Evaluate model
predictions = model.predict(X_test)

print("Model Accuracy:",
      accuracy_score(y_test, predictions))

# Predict new documents
print("\n===== DOCUMENT CLASSIFIER =====")

while True:

    text = input("\nEnter document text (exit to stop): ")

    if text.lower() == "exit":
        print("Program closed.")
        break

    if not text.strip():
        print("Please enter some text.")
        continue

    prediction = model.predict([text])[0]

    probabilities = model.predict_proba([text])[0]
    confidence = max(probabilities) * 100

    print("Predicted Category:", prediction)
    print("Model Confidence:", round(confidence, 2), "%")

