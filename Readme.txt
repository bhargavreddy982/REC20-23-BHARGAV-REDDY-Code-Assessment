Running the Project

Install dependencies:

pip install -r requirements.txt

Run retrieval:

python src/retrieve.py

(ask questions)

Run evaluation:

python src/evaluate.py





The system:

Extracts text from SEC 10-Q PDFs
Chunks documents at page level
Uses TF-IDF and Cosine Similarity for retrieval
Returns Top-K relevant pages for a user query
Provides source attribution (PDF + page number)




Dataset:

Companies used:

Apple (AAPL)
Amazon (AMZN)
Intel (INTC)
Microsoft (MSFT)
NVIDIA (NVDA)

Documents are stored in:

data/docs/

Evaluation questions are available in:

data/qna/qna_data_mini.csv


Chunking Strategy:

Page-level chunking was used instead of fixed-size character chunking.


Retrieval:

Retrieval is performed using:

TF-IDF Vectorizer


Evaluation Metrics:
Hit Rate@5

Measures whether the correct document appears in the Top-5 retrieved results.

Precision@1

Measures whether the first retrieved document is the correct document.

Mean Reciprocal Rank (MRR)