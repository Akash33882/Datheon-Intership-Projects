
from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader

# 1. Specify the PDF location
pdf_path = Path("docs/notes.pdf")

# 2. Check whether the PDF exists
if not pdf_path.exists():
    print("PDF file not found!")

else:
    # 3. Load the PDF page by page
    loader = PyPDFLoader(str(pdf_path), mode="page")
    pages = loader.load()

    # 4. Display the number of loaded pages
    print("Total pages:", len(pages))

    # 5. Display text from the first page
    if pages:
        print("\n--- Page 1 ---\n")
        print(pages[1].page_content[:500])
        print("\nPage metadata:", pages[0].metadata)
