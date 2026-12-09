
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report

# Sample transaction dataset
data = {
    "amount": [100, 200, 150, 5000, 7000, 120, 9000,
               300, 8000, 250, 6000, 180, 9500, 400],
    "hour": [10, 12, 14, 2, 3, 11, 1,
             15, 2, 13, 4, 10, 1, 16],
    "international": [0, 0, 0, 1, 1, 0, 1,
                      0, 1, 0, 1, 0, 1, 0],
    "fraud": [0, 0, 0, 1, 1, 0, 1,
              0, 1, 0, 1, 0, 1, 0]
}

df = pd.DataFrame(data)

# Separate features and target
X = df[["amount", "hour", "international"]]
y = df["fraud"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42
)

# Train model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

# Evaluate model
predictions = model.predict(X_test)

print("Model Accuracy:",
      accuracy_score(y_test, predictions))

print("\nClassification Report:")
print(classification_report(y_test, predictions, zero_division=0))

# Predict new transaction
new_transaction = pd.DataFrame([{
    "amount": 8500,
    "hour": 2,
    "international": 1
}])

result = model.predict(new_transaction)

if result[0] == 1:
    print("\nAlert: Potentially Fraudulent Transaction!")
else:
    print("\nTransaction Classified as Normal.")



