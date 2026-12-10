
import pandas as pd

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix

# Sample customer dataset
data = {
    "age": [22, 35, 45, 28, 50, 23, 40, 32,
            55, 26, 48, 30, 60, 25, 38, 42],
    "monthly_bill": [200, 500, 700, 250, 900, 180,
                     650, 400, 1000, 220, 850, 350,
                     1100, 190, 600, 750],
    "tenure": [2, 24, 36, 3, 48, 1, 30, 12,
               60, 2, 42, 10, 72, 1, 28, 35],
    "support_calls": [5, 1, 0, 4, 0, 6, 1, 2,
                      0, 5, 1, 3, 0, 7, 2, 1],
    "churn": [1, 0, 0, 1, 0, 1, 0, 0,
              0, 1, 0, 0, 0, 1, 0, 0]
}

df = pd.DataFrame(data)

# Features and target
X = df.drop("churn", axis=1)
y = df["churn"]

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
    max_depth=5,
    random_state=42
)

model.fit(X_train, y_train)

# Model evaluation
predictions = model.predict(X_test)

print("Model Accuracy:",
      accuracy_score(y_test, predictions))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, predictions))

# New customer prediction
new_customer = pd.DataFrame([{
    "age": 29,
    "monthly_bill": 800,
    "tenure": 3,
    "support_calls": 5
}])

prediction = model.predict(new_customer)[0]
probability = model.predict_proba(new_customer)[0][1]

print("\n===== CUSTOMER ANALYSIS =====")

if prediction == 1:
    print("Customer may leave the service.")
else:
    print("Customer may continue the service.")

print("Predicted churn probability:",
      round(probability * 100, 2), "%")

