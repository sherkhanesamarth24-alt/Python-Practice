
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity

# Sample user ratings
data = {
    "User": [
        "Sam", "Sam", "Sam",
        "Alex", "Alex", "Alex",
        "John", "John", "John",
        "Emma", "Emma", "Emma"
    ],
    "Book": [
        "Python Basics", "AI Future", "Data Science",
        "Python Basics", "Machine Learning", "AI Future",
        "Data Science", "Machine Learning", "Deep Learning",
        "Python Basics", "Deep Learning", "AI Future"
    ],
    "Rating": [
        5, 4, 5,
        4, 5, 4,
        5, 4, 5,
        3, 5, 4
    ]
}

df = pd.DataFrame(data)

# Create user-book matrix
matrix = df.pivot_table(
    index="User",
    columns="Book",
    values="Rating"
).fillna(0)

# Calculate user similarity
similarity = cosine_similarity(matrix)

similarity_df = pd.DataFrame(
    similarity,
    index=matrix.index,
    columns=matrix.index
)

def recommend_books(username):

    if username not in matrix.index:
        print("User not found!")
        return

    # Find similar users
    similar_users = similarity_df[username].drop(username)
    similar_users = similar_users.sort_values(ascending=False)

    # Get books not yet rated
    user_ratings = matrix.loc[username]
    unseen_books = user_ratings[user_ratings == 0].index

    scores = {}

    for book in unseen_books:
        total_score = 0
        total_weight = 0

        for other_user, similarity_score in similar_users.items():
            rating = matrix.loc[other_user, book]

            if rating > 0:
                total_score += rating * similarity_score
                total_weight += similarity_score

        if total_weight > 0:
            scores[book] = total_score / total_weight

    if not scores:
        print("No recommendations available.")
        return

    recommendations = sorted(
        scores.items(),
        key=lambda item: item[1],
        reverse=True
    )

    print("\nRecommended Books for", username)

    for book, score in recommendations[:5]:
        print(f"{book}: Score {score:.2f}")


# Main program
print("Available users:", list(matrix.index))

username = input("Enter your username: ")

recommend_books(username)

