from retrieve import retrieve
import pandas as pd

df = pd.read_csv("data/qna/qna_data_mini.csv")

hits = 0
mrr = 0
total = 0

for _, row in df.head(10).iterrows():

    question = row["Question"]
    expected = str(row["Source Docs"]).upper()

    retrieved = retrieve(question)

    hit = False
    rank = None

    for i, result in enumerate(retrieved):

        doc = result["source"].upper()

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

    total += 1

    print("\n" + "=" * 80)
    print("Question:", question)
    print("Expected:", expected)

    print("\nRetrieved Docs:")
    for r in retrieved:
        print(f"- {r['source']} (Page {r['page']})")

    print("\nHit:", int(hit))

    if rank:
        print("Rank:", rank)

hit_rate = hits / total
mrr_score = mrr / total

print("\n" + "=" * 80)
print("FINAL EVALUATION")
print("=" * 80)

print(f"Questions Evaluated : {total}")
print(f"Hit Rate@5          : {hit_rate:.2f}")
print(f"MRR                 : {mrr_score:.2f}")