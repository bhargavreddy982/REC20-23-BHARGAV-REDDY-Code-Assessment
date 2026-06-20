from pathlib import Path
from pypdf import PdfReader
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

print("Loading SEC filings...")

chunks = []

# Load PDFs
for pdf_file in Path("data/docs").glob("*.pdf"):
    print(f"Processing {pdf_file.name}")

    reader = PdfReader(str(pdf_file))

    for page_num, page in enumerate(reader.pages, start=1):

        text = page.extract_text()

        if text and text.strip():

            chunks.append({
                "text": text,
                "source": pdf_file.name,
                "page": page_num
            })

print(f"\nLoaded {len(chunks)} pages")

# Build TF-IDF matrix
texts = [chunk["text"] for chunk in chunks]

vectorizer = TfidfVectorizer(
    stop_words="english",
    max_features=10000
)

matrix = vectorizer.fit_transform(texts)


def retrieve(question, top_k=5):

    query_vec = vectorizer.transform([question])

    scores = cosine_similarity(query_vec, matrix)[0]

    top_indices = scores.argsort()[-top_k:][::-1]

    results = []

    for idx in top_indices:

        results.append({
            "source": chunks[idx]["source"],
            "page": chunks[idx]["page"],
            "score": float(scores[idx]),
            "text": chunks[idx]["text"][:500]
        })

    return results


if __name__ == "__main__":

    question = input("Question: ")

    results = retrieve(question)

    print("\n" + "=" * 80)
    print("TOP RETRIEVED RESULTS")
    print("=" * 80)

    for result in results:

        print("\n")
        print("Source:", result["source"])
        print("Page:", result["page"])
        print("Score:", round(result["score"], 4))
        print("-" * 80)
        print(result["text"])