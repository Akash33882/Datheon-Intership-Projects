import os
import uuid
from io import BytesIO
from pathlib import Path

from pypdf import PdfReader
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_chroma import Chroma


def create_pdf_index(pdf_bytes, filename):

    # Step 1: Read uploaded PDF
    reader = PdfReader(BytesIO(pdf_bytes))

    if len(reader.pages) > 30:
        raise ValueError("Use a PDF with 30 pages or fewer.")

    documents = []

    # Step 2: Extract text page by page
    for page_number, page in enumerate(reader.pages):

        text = page.extract_text() or ""

        if text.strip():
            documents.append(
                Document(
                    page_content=text,
                    metadata={
                        "source": Path(filename).name,
                        "page": page_number
                    }
                )
            )

    if not documents:
        raise ValueError(
            "No readable text found in this PDF."
        )

    # Step 3: Split into smaller chunks
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=150
    )

    chunks = splitter.split_documents(documents)

    # Step 4: Initialize Gemini Embeddings
    embeddings = GoogleGenerativeAIEmbeddings(
        model="gemini-embedding-001",
        google_api_key=os.environ["GOOGLE_API_KEY"]
    )

    # Step 5: Create a separate in-memory collection
    vector_store = Chroma.from_documents(
    documents=chunks,
    embedding=embeddings,
    collection_name=f"upload_{uuid.uuid4().hex}",
    persist_directory="./uploaded_chroma_db"
    )

    return vector_store, len(reader.pages), len(chunks)
