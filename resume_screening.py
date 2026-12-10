
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class ResumeScreening:

    def __init__(self, resume, job_description):
        self.resume = resume
        self.job_description = job_description

    def calculate_similarity(self):

        documents = [
            self.resume,
            self.job_description
        ]

        vectorizer = TfidfVectorizer(
            stop_words="english",
            ngram_range=(1, 2)
        )

        vectors = vectorizer.fit_transform(documents)

        similarity = cosine_similarity(
            vectors[0:1],
            vectors[1:2]
        )[0][0]

        return similarity * 100

    def analyze_resume(self):

        score = self.calculate_similarity()

        print("\n===== RESUME ANALYSIS =====")
        print(f"Similarity Score: {score:.2f}%")

        if score >= 70:
            print("High text similarity")
        elif score >= 40:
            print("Moderate text similarity")
        else:
            print("Low text similarity")

        return score


# Sample resume
resume = """
Python developer with knowledge of machine learning,
data science, SQL, pandas, numpy and scikit-learn.
Experience in developing AI projects and data analysis.
"""

# Job description
job_description = """
Looking for an AI ML engineer skilled in Python,
machine learning, SQL, data analysis, pandas,
numpy and deep learning.
"""

# Run screening
screening = ResumeScreening(
    resume,
    job_description
)

screening.analyze_resume()
