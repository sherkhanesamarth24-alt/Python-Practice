
import numpy as np
import matplotlib.pyplot as plt
import tensorflow as tf

from sklearn.preprocessing import MinMaxScaler
from sklearn.metrics import mean_squared_error


# Generate sample time-series data
np.random.seed(42)

time = np.arange(1000)

data = (
    np.sin(time * 0.02)
    + 0.5 * np.sin(time * 0.05)
    + np.random.normal(0, 0.1, 1000)
)

data = data.reshape(-1, 1)


# Normalize data
scaler = MinMaxScaler()

scaled_data = scaler.fit_transform(data)


# Create sequences
def create_sequences(dataset, window=30):

    X, y = [], []

    for i in range(window, len(dataset)):

        X.append(dataset[i-window:i])
        y.append(dataset[i])

    return np.array(X), np.array(y)


X, y = create_sequences(scaled_data)


# Chronological train-test split
split = int(len(X) * 0.8)

X_train = X[:split]
X_test = X[split:]

y_train = y[:split]
y_test = y[split:]


# Build LSTM model
model = tf.keras.Sequential([

    tf.keras.layers.Input(shape=(30, 1)),

    tf.keras.layers.LSTM(
        64,
        return_sequences=True
    ),

    tf.keras.layers.Dropout(0.2),

    tf.keras.layers.LSTM(32),

    tf.keras.layers.Dense(16, activation="relu"),

    tf.keras.layers.Dense(1)

])


# Compile model
model.compile(
    optimizer="adam",
    loss="mse",
    metrics=["mae"]
)


# Train model
history = model.fit(
    X_train,
    y_train,
    epochs=15,
    batch_size=32,
    validation_split=0.1,
    shuffle=False
)


# Predict
predictions = model.predict(X_test)

predictions = scaler.inverse_transform(predictions)

actual = scaler.inverse_transform(y_test)


# Evaluate
mse = mean_squared_error(actual, predictions)

print("\nMean Squared Error:", round(mse, 4))


# Visualize predictions
plt.figure(figsize=(12, 5))

plt.plot(actual, label="Actual Values")
plt.plot(predictions, label="Predicted Values")

plt.title("LSTM Time Series Forecasting")
plt.xlabel("Time")
plt.ylabel("Value")

plt.legend()
plt.show()


# Save model
model.save("lstm_forecasting.keras")

print("\nModel saved successfully!")

