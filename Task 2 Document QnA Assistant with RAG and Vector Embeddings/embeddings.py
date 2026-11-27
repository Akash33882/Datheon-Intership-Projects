
import os
from pathlib import Path
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings

# 1. Load API key
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("GEMINI_API_KEY missing!")

os.environ["GOOGLE_API_KEY"] = api_key

# 2. Load PDF
pdf_path = Path("docs/notes.pdf")

if not pdf_path.exists():
    raise FileNotFoundError("notes.pdf not found!")

loader = PyPDFLoader(str(pdf_path), mode="page")
pages = loader.load()

# 3. Split PDF into chunks
splitter = RecursiveCharacterTextSplitter(
    chunk_size=800,
    chunk_overlap=150
)

chunks = splitter.split_documents(pages)

print("Total chunks:", len(chunks))

if not chunks:
    raise ValueError("No text chunks found in PDF!")

# 4. Select the first 3 chunks for testing
sample_chunks = chunks[:3]

# 5. Extract text from chunks
texts = [chunk.page_content for chunk in sample_chunks]

# 6. Initialize embedding model
embeddings = GoogleGenerativeAIEmbeddings(
    model="gemini-embedding-001"
)

# 7. Generate embeddings
vectors = embeddings.embed_documents(texts)

# 8. Display results
for index, vector in enumerate(vectors):
    print(f"\nChunk {index + 1}")
    print("Dimensions:", len(vector))
    print("First 5 numbers:", vector[:5])

    page = sample_chunks[index].metadata.get("page", 0) + 1
    print("Source page:", page)
