
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler


class NetworkAnomalyDetector:

    def __init__(self):
        self.scaler = StandardScaler()

        self.model = IsolationForest(
            n_estimators=150,
            contamination=0.05,
            random_state=42
        )

    def generate_data(self):

        np.random.seed(42)

        normal_data = np.column_stack([
            np.random.normal(500, 100, 500),
            np.random.normal(50, 10, 500),
            np.random.normal(100, 20, 500)
        ])

        unusual_data = np.column_stack([
            np.random.uniform(1500, 3000, 25),
            np.random.uniform(150, 300, 25),
            np.random.uniform(400, 800, 25)
        ])

        data = np.vstack([
            normal_data,
            unusual_data
        ])

        return pd.DataFrame(
            data,
            columns=[
                "network_bytes",
                "packet_count",
                "connection_duration"
            ]
        )

    def train_model(self, data):

        scaled_data = self.scaler.fit_transform(data)

        self.model.fit(scaled_data)

        print("Anomaly detection model trained!")

    def detect(self, data):

        scaled_data = self.scaler.transform(data)

        predictions = self.model.predict(scaled_data)

        data = data.copy()

        data["status"] = np.where(
            predictions == -1,
            "Anomaly",
            "Normal"
        )

        return data

    def visualize(self, results):

        colors = results["status"].map({
            "Normal": "blue",
            "Anomaly": "red"
        })

        plt.figure(figsize=(10, 6))

        plt.scatter(
            results["network_bytes"],
            results["packet_count"],
            c=colors,
            alpha=0.7
        )

        plt.xlabel("Network Bytes")
        plt.ylabel("Packet Count")

        plt.title("Network Traffic Anomaly Detection")

        plt.show()


def main():

    detector = NetworkAnomalyDetector()

    data = detector.generate_data()

    detector.train_model(data)

    results = detector.detect(data)

    print("\n===== DETECTION REPORT =====")

    print(results["status"].value_counts())

    print("\nSample Results:")
    print(results.head(10))

    results.to_csv(
        "network_anomaly_report.csv",
        index=False
    )

    detector.visualize(results)

    print("\nReport saved successfully!")


if __name__ == "__main__":
    main()

