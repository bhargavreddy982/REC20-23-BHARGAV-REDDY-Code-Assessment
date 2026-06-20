from retrieve import retrieve
import pandas as pd

df = pd.read_csv("data/qna/qna_data_mini.csv")

hits = 0
mrr = 0

for _, row in df.head(10).iterrows():

    question = row["Question"]
    expected = str(row["Source Docs"]).upper()

    retrieved = retrieve(question)

    hit = False
    rank = None

    for i, doc in enumerate(retrieved):

        doc = doc.upper()

        if (
            ("AAPL" in expected and "AAPL" in doc)
            or ("MSFT" in expected and "MSFT" in doc)
            or ("INTC" in expected and "INTC" in doc)
            or ("NVDA" in expected and "NVDA" in doc)
            or ("AMZN" in expected and "AMZN" in doc)
        ):
            hit = True
            rank = i + 1
            break

    hits += int(hit)

    if rank:
        mrr += 1 / rank

    print("\nQuestion:", question)
    print("Expected:", expected)
    print("Retrieved:", retrieved)
    print("Hit:", int(hit))