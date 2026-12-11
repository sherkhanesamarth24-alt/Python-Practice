
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class MovieRecommender:

    def __init__(self):
        self.movies = pd.DataFrame({
            "title": [
                "Interstellar",
                "Inception",
                "The Dark Knight",
                "Titanic",
                "Avatar",
                "The Matrix",
                "Gravity",
                "Joker"
            ],

            "genre": [
                "sci-fi space adventure",
                "sci-fi thriller dream",
                "action crime thriller",
                "romance drama",
                "sci-fi adventure fantasy",
                "sci-fi action technology",
                "space science drama",
                "crime psychological drama"
            ]
        })

        self.vectorizer = TfidfVectorizer()
        self.movie_vectors = self.vectorizer.fit_transform(
            self.movies["genre"]
        )

        self.similarity = cosine_similarity(
            self.movie_vectors
        )

    def recommend(self, movie_name, top_n=3):

        matches = self.movies[
            self.movies["title"].str.lower()
            == movie_name.lower()
        ]

        if matches.empty:
            print("Movie not found!")
            return

        index = matches.index[0]

        scores = list(enumerate(self.similarity[index]))

        scores = sorted(
            scores,
            key=lambda x: x[1],
            reverse=True
        )

        print("\nRecommended Movies:")

        count = 0

        for movie_index, score in scores:

            if movie_index == index:
                continue

            movie = self.movies.iloc[movie_index]["title"]

            print(
                f"{movie} - Similarity: {score * 100:.2f}%"
            )

            count += 1

            if count == top_n:
                break


# Main program
recommender = MovieRecommender()

print("===== MOVIE RECOMMENDATION SYSTEM =====")

print("\nAvailable Movies:")

for movie in recommender.movies["title"]:
    print("-", movie)

choice = input("\nEnter your favourite movie: ")

recommender.recommend(choice)

