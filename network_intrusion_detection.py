
import pandas as pd
import numpy as np

from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler

# Generate sample network traffic data
np.random.seed(42)

data = pd.DataFrame({
    "packet_size": np.random.normal(500, 100, 200),
    "connection_duration": np.random.normal(10, 3, 200),
    "failed_requests": np.random.poisson(1, 200),
    "bytes_transferred": np.random.normal(5000, 1000, 200)
})

# Add synthetic unusual samples
unusual = pd.DataFrame({
    "packet_size": [2000, 2500, 1800],
    "connection_duration": [60, 80, 70],
    "failed_requests": [15, 20, 18],
    "bytes_transferred": [30000, 40000, 35000]
})

data = pd.concat([data, unusual], ignore_index=True)

# Scale features
scaler = StandardScaler()
scaled_data = scaler.fit_transform(data)

# Train anomaly detection model
model = IsolationForest(
    contamination=0.02,
    random_state=42
)

model.fit(scaled_data)

# Predict unusual traffic
predictions = model.predict(scaled_data)

data["Status"] = [
    "Normal Traffic" if value == 1
    else "Unusual Traffic"
    for value in predictions
]

# Display results
print("\n===== NETWORK ANALYSIS =====")
print(data.tail(15).to_string(index=False))

print("\n===== SUMMARY =====")

print(data["Status"].value_counts())

# Test new sample
new_traffic = pd.DataFrame([{
    "packet_size": 2200,
    "connection_duration": 75,
    "failed_requests": 17,
    "bytes_transferred": 32000
}])

new_scaled = scaler.transform(new_traffic)
result = model.predict(new_scaled)[0]

if result == -1:
    print("\nWarning: Unusual traffic detected!")
else:
    print("\nTraffic appears normal.")
