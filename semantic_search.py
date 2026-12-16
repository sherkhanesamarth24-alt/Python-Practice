
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

# Load AI embedding model
print("Loading AI model...")

model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

# Sample document database
documents = [
    "Python is a popular programming language.",
    "Machine learning helps computers learn from data.",
    "Deep learning uses neural networks.",
    "Artificial intelligence makes machines intelligent.",
    "Data science involves analyzing large datasets.",
    "Computer vision helps computers understand images.",
    "Natural language processing works with human language.",
    "Cybersecurity protects computers and networks.",
    "Cloud computing provides internet-based services.",
    "Web development creates websites and applications."
]

# Generate document embeddings
document_embeddings = model.encode(documents)

def search_documents(query):

    query_embedding = model.encode([query])

    scores = cosine_similarity(
        query_embedding,
        document_embeddings
    )[0]

    results = np.argsort(scores)[::-1]

    print("\nSearch Results:")

    for index in results[:5]:
        print(
            f"\nScore: {scores[index]:.3f}"
        )
        print(documents[index])


def main():

    print("\n===== AI SEMANTIC SEARCH =====")

    while True:

        query = input(
            "\nEnter search query (exit to stop): "
        )

        if query.lower() == "exit":
            print("Search engine closed.")
            break

        if query.strip():
            search_documents(query)
        else:
            print("Please enter a search query.")


if __name__ == "__main__":
    main()
