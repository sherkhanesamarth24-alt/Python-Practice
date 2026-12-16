

from pypdf import PdfReader
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import re

def extract_pdf_text(file_path):
    reader = PdfReader(file_path)

    pages = []

    for page in reader.pages:
        text = page.extract_text()

        if text:
            pages.append(text)

    return "\n".join(pages)


def split_into_chunks(text, chunk_size=100):
    sentences = re.split(r'(?<=[.!?])\s+', text)

    chunks = []

    for i in range(0, len(sentences), chunk_size):
        chunk = " ".join(sentences[i:i + chunk_size])

        if chunk.strip():
            chunks.append(chunk)

    return chunks


def answer_question(question, chunks):

    if not chunks:
        return "No readable text found in the PDF."

    documents = chunks + [question]

    vectorizer = TfidfVectorizer(stop_words="english")
    vectors = vectorizer.fit_transform(documents)

    similarity = cosine_similarity(
        vectors[-1],
        vectors[:-1]
    )[0]

    best_index = similarity.argmax()
    best_score = similarity[best_index]

    if best_score < 0.05:
        return "No relevant information found."

    return chunks[best_index]


def main():

    file_path = input("Enter PDF file path: ")

    try:
        text = extract_pdf_text(file_path)
    except Exception as error:
        print("PDF error:", error)
        return

    chunks = split_into_chunks(text)

    print("\nPDF loaded successfully!")
    print("Total chunks:", len(chunks))

    while True:

        question = input("\nAsk a question (exit to stop): ")

        if question.lower() == "exit":
            print("Goodbye!")
            break

        answer = answer_question(question, chunks)

        print("\nRelevant PDF Content:")
        print(answer)


if __name__ == "__main__":
    main()
