
import os
from pathlib import Path
from dotenv import load_dotenv

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_chroma import Chroma

# 1. Load Gemini API key
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY is missing!")

os.environ["GOOGLE_API_KEY"] = api_key

# 2. Load PDF
pdf_path = Path("docs/notes.pdf")

if not pdf_path.exists():
    raise FileNotFoundError("PDF not found!")

loader = PyPDFLoader(str(pdf_path), mode="page")
pages = loader.load()

# 3. Split PDF into chunks
splitter = RecursiveCharacterTextSplitter(
    chunk_size=800,
    chunk_overlap=150
)

chunks = splitter.split_documents(pages)

# Remove empty chunks
chunks = [c for c in chunks if c.page_content.strip()]

if not chunks:
    raise ValueError("No text found in PDF!")

print("Total chunks:", len(chunks))

# 4. Create embedding model
embeddings = GoogleGenerativeAIEmbeddings(
    model="gemini-embedding-001"
)

# 5. Create persistent ChromaDB database
vector_store = Chroma(
    collection_name="study_notes",
    embedding_function=embeddings,
    persist_directory="./chroma_db"
)

# 6. Check whether documents are already stored
stored_ids = vector_store.get(include=[])["ids"]
print("Chunks in PDF:", len(chunks))
print("Chunks stored in database:", len(stored_ids))

if stored_ids:
    print("Database already contains documents.")
    print("Skipping indexing to avoid duplicates.")

else:
    # 7. Add chunks with unique IDs
    ids = [f"notes-{i}" for i in range(len(chunks))]

    vector_store.add_documents(
        documents=chunks,
        ids=ids
    )

    print("Documents stored successfully!")

print("Database is ready!")
