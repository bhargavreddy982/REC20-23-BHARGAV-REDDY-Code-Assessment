from pathlib import Path
from pypdf import PdfReader

all_chunks = []

DOCS_DIR = Path("data/docs")

for pdf_file in DOCS_DIR.glob("*.pdf"):

    print(f"Processing {pdf_file.name}")

    reader = PdfReader(str(pdf_file))

    for page_num, page in enumerate(reader.pages, start=1):

        page_text = page.extract_text()

        if not page_text:
            continue

        page_text = page_text.strip()

        all_chunks.append(
            {
                "text": page_text,
                "source": pdf_file.name,
                "page": page_num
            }
        )

print(f"\nTotal chunks: {len(all_chunks)}")

print("\nSample chunk:")
print("=" * 80)
print(f"Source: {all_chunks[0]['source']}")
print(f"Page: {all_chunks[0]['page']}")
print("=" * 80)
print(all_chunks[0]["text"][:1000])