
from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

# Step 1: Specify the PDF file
pdf_path = Path("docs/notes.pdf")

if not pdf_path.exists():
    raise FileNotFoundError("PDF file not found!")

# Step 2: Load PDF pages
loader = PyPDFLoader(str(pdf_path), mode="page")
pages = loader.load()

print("Total PDF pages:", len(pages))

# Step 3: Create the text splitter
splitter = RecursiveCharacterTextSplitter(
    chunk_size=800,
    chunk_overlap=150
)

# Step 4: Split pages into chunks
chunks = splitter.split_documents(pages)

print("Total chunks created:", len(chunks))

# Step 5: Display the first 3 chunks
for index, chunk in enumerate(chunks[:3]):

    print(f"\n----- CHUNK {index + 1} -----")

    print(chunk.page_content)

    print("\nCharacters:", len(chunk.page_content))

    print("Page:", chunk.metadata.get("page", 0) + 1)
