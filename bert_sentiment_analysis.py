
import torch
from transformers import pipeline


class SentimentAnalyzer:

    def __init__(self):

        print("Loading BERT sentiment model...")

        self.device = 0 if torch.cuda.is_available() else -1

        self.analyzer = pipeline(
            "sentiment-analysis",
            model="distilbert/distilbert-base-uncased-finetuned-sst-2-english",
            device=self.device
        )

        print("Model loaded successfully!")

    def analyze(self, text):

        if not text.strip():
            print("Please enter valid text.")
            return

        result = self.analyzer(text)[0]

        label = result["label"]
        confidence = result["score"] * 100

        print("\n===== SENTIMENT REPORT =====")

        print("Input Text:", text)
        print("Sentiment:", label)
        print(f"Confidence: {confidence:.2f}%")

        if label == "POSITIVE":
            print("Interpretation: Positive sentiment detected.")

        else:
            print("Interpretation: Negative sentiment detected.")


def main():

    model = SentimentAnalyzer()

    while True:

        print("\n1. Analyze Text")
        print("2. Exit")

        choice = input("Enter choice: ")

        if choice == "1":

            text = input("\nEnter your text: ")

            model.analyze(text)

        elif choice == "2":

            print("Program closed.")
            break

        else:

            print("Invalid choice!")


if __name__ == "__main__":
    main()

