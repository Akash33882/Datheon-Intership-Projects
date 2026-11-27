
import os
from pathlib import Path
from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_chroma import Chroma

# Step 1: Load API key
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found!")

os.environ["GOOGLE_API_KEY"] = api_key

# Step 2: Check whether database exists
if not Path("chroma_db").exists():
    raise FileNotFoundError("Run vector_store.py first!")

# Step 3: Initialize Gemini Embeddings
embeddings = GoogleGenerativeAIEmbeddings(
    model="gemini-embedding-001"
)

# Step 4: Connect to existing ChromaDB
vector_store = Chroma(
    collection_name="study_notes",
    embedding_function=embeddings,
    persist_directory="./chroma_db"
)

# Step 5: Get the user's question
question = input("Ask a question about your PDF: ").strip()

if not question:
    print("Please enter a valid question.")

else:
    # Step 6: Find the 3 most relevant chunks
    results = vector_store.similarity_search_with_score(
        question,
        k=3
    )

    # Step 7: Display search results
    for index, (document, distance) in enumerate(results, 1):

        print(f"\n--- RESULT {index} ---")

        print(document.page_content)

        # Extract source information
        source = document.metadata.get("source", "Unknown")
        page = document.metadata.get("page")

        print("\nSource:", Path(source).name)
        print("Page:", page + 1 if page is not None else "Unknown")
        print("Distance:", round(distance, 4))
