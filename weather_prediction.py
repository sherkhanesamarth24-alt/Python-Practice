
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error

# Sample weather dataset
data = {
    "humidity": [40, 45, 50, 55, 60, 65, 70, 75, 80, 85,
                 42, 48, 53, 58, 63, 68, 73, 78, 83, 88],
    "wind_speed": [5, 7, 6, 8, 10, 9, 12, 11, 13, 15,
                   4, 6, 7, 9, 8, 10, 11, 13, 14, 16],
    "pressure": [1015, 1013, 1012, 1010, 1008,
                 1007, 1005, 1003, 1002, 1000,
                 1016, 1014, 1011, 1009, 1008,
                 1006, 1004, 1002, 1001, 999],
    "temperature": [32, 31, 30, 29, 28, 27, 26, 25, 24, 23,
                    33, 32, 30, 29, 28, 27, 26, 24, 23, 22]
}

df = pd.DataFrame(data)

X = df[["humidity", "wind_speed", "pressure"]]
y = df["temperature"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

# Evaluate model
predictions = model.predict(X_test)

mae = mean_absolute_error(y_test, predictions)

print("Model Evaluation")
print("Mean Absolute Error:", round(mae, 2))

# Predict new temperature
print("\nEnter weather details")

humidity = float(input("Humidity (%): "))
wind = float(input("Wind speed (km/h): "))
pressure = float(input("Pressure (hPa): "))

new_data = pd.DataFrame([{
    "humidity": humidity,
    "wind_speed": wind,
    "pressure": pressure
}])

prediction = model.predict(new_data)[0]

print("\nPredicted Temperature:",
      round(prediction, 2), "°C")

