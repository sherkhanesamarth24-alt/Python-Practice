
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report

# Sample audio feature dataset
data = {
    "tempo": [120, 125, 130, 90, 95, 100,
              140, 145, 150, 80, 85, 88,
              110, 115, 118, 160, 155, 165],
    "energy": [0.9, 0.85, 0.88, 0.4, 0.45, 0.5,
               0.95, 0.92, 0.97, 0.3, 0.35, 0.4,
               0.6, 0.65, 0.7, 0.98, 0.96, 0.99],
    "danceability": [0.8, 0.75, 0.82, 0.4, 0.45, 0.5,
                     0.9, 0.88, 0.92, 0.3, 0.35, 0.4,
                     0.6, 0.65, 0.7, 0.95, 0.93, 0.97],
    "genre": [
        "Pop", "Pop", "Pop",
        "Classical", "Classical", "Classical",
        "EDM", "EDM", "EDM",
        "Jazz", "Jazz", "Jazz",
        "Rock", "Rock", "Rock",
        "EDM", "EDM", "EDM"
    ]
}

df = pd.DataFrame(data)

X = df[["tempo", "energy", "danceability"]]
y = df["genre"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.25,
    random_state=42,
    stratify=y
)

# Train model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

# Evaluate model
predictions = model.predict(X_test)

print("Accuracy:", accuracy_score(y_test, predictions))
print(classification_report(y_test, predictions))

# Predict new music genre
print("\n===== MUSIC GENRE PREDICTOR =====")

tempo = float(input("Enter tempo (BPM): "))
energy = float(input("Enter energy (0 to 1): "))
danceability = float(input("Enter danceability (0 to 1): "))

new_song = pd.DataFrame([{
    "tempo": tempo,
    "energy": energy,
    "danceability": danceability
}])

prediction = model.predict(new_song)

print("\nPredicted Genre:", prediction[0])

