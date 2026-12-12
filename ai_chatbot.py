
import random
import re

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class AIChatbot:

    def __init__(self):

        self.questions = [
            "hello",
            "hi",
            "how are you",
            "what is your name",
            "what can you do",
            "tell me about python",
            "what is machine learning",
            "what is artificial intelligence",
            "how can I learn coding",
            "thank you",
            "goodbye"
        ]

        self.responses = [
            ["Hello! How can I help you?"],
            ["Hi! Welcome to the chatbot."],
            ["I'm doing great! How are you?"],
            ["I'm Python AI Chatbot."],
            ["I can answer basic programming questions."],
            ["Python is a popular programming language."],
            ["Machine learning allows computers to learn from data."],
            ["AI enables machines to perform intelligent tasks."],
            ["Start with Python basics and practise daily."],
            ["You're welcome!"],
            ["Goodbye! Have a great day."]
        ]

        self.vectorizer = TfidfVectorizer(
            ngram_range=(1, 2),
            stop_words="english"
        )

        self.question_vectors = (
            self.vectorizer.fit_transform(self.questions)
        )

    def get_response(self, user_input):

        if not user_input.strip():
            return "Please enter a message."

        user_vector = self.vectorizer.transform(
            [user_input]
        )

        similarity = cosine_similarity(
            user_vector,
            self.question_vectors
        )[0]

        best_match = similarity.argmax()
        confidence = similarity[best_match]

        if confidence < 0.25:
            return "Sorry, I don't understand. Can you rephrase?"

        return random.choice(self.responses[best_match])

    def start(self):

        print("\n===== AI CUSTOMER SUPPORT CHATBOT =====")
        print("Type 'exit' to stop.\n")

        while True:

            user_input = input("You: ")

            if user_input.lower().strip() == "exit":
                print("Bot: Goodbye!")
                break

            response = self.get_response(user_input)

            print("Bot:", response)


if __name__ == "__main__":

    chatbot = AIChatbot()
    chatbot.start()

