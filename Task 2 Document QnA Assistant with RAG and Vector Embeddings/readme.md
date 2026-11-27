# 📚 Document Q&A Assistant with RAG & Vector Embeddings

### Datheon Internship — Task 2

A Python-based Generative AI application that answers questions using information retrieved from PDF documents.

Built using **Retrieval-Augmented Generation (RAG)**, Google Gemini, LangChain and ChromaDB.

## Project Overview

Traditional LLMs generate answers using their existing knowledge. This application uses a RAG pipeline to retrieve relevant information from user-provided documents before generating an answer.

The goal is to provide helpful, document-grounded answers with references to the original PDF pages.

## Features

- PDF document loading and text extraction
- Recursive text chunking with page metadata
- Vector embedding generation using Gemini
- Persistent vector storage using ChromaDB
- Semantic search over document content
- Document-grounded question answering
- PDF source and page references
- Missing-information handling through prompt instructions
- Basic API error handling
- Multiple questions within one terminal session

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application |
| LangChain | Document loading and text processing |
| Google Gemini API | Answer generation |
| Gemini Embeddings | Text vectorization |
| ChromaDB | Vector database and similarity search |
| PyPDF | PDF text extraction |
| python-dotenv | Environment configuration |

## System Architecture

```text
PDF Document
     |
     v
PDF Loader
     |
     v
Document Chunking
     |
     v
Gemini Embeddings
     |
     v
ChromaDB Vector Store
     |
     v
User Question
     |
     v
Semantic Search
     |
     v
Relevant Document Context
     |
     v
Gemini LLM
     |
     v
Answer + Source References
```

## Installation and Setup

**Requirements:** Python 3.12 and a Gemini API key.

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/datheon-task-2-rag.git
cd datheon-task-2-rag
```

Replace the placeholder URL with your repository's actual URL.

### 2. Create a virtual environment

```bash
python -m venv .venv312
```

On Windows PowerShell:

```powershell
.\.venv312\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure the API key

Copy `.env.example` to `.env` and enter your Gemini API key.

### 5. Add a PDF document

Place your own text-based PDF file at:

`docs/notes.pdf`

### 6. Create the vector database

```bash
python vector_store.py
```

### 7. Run the RAG assistant

```bash
python rag_final.py
```

Enter questions about the PDF and type `exit` to stop.

## Example Usage

**Question:**

What is method overloading in Java?

**Expected behavior:**

The application retrieves matching passages from the PDF, generates a document-grounded explanation, and displays source references with PDF page numbers.

Answers depend on the contents of the provided document.

## Testing

The project is evaluated for retrieval relevance, answer accuracy, citation correctness, missing-information handling and error handling.

See `TEST_RESULTS.md` for the recorded results.

## Limitations

- Supports text-based PDFs; scanned PDFs may require OCR.
- Retrieval can return irrelevant chunks for unrelated questions.
- LLM-generated answers and citations still require verification.
- API usage depends on provider quotas and availability.
- The current database indexing script is designed for a simple single-document workflow.

## Future Improvements

- Multiple PDF uploads
- Streamlit web interface
- Conversation history
- Improved evidence verification
- Automatic document updates
- OCR support for scanned PDFs

## Internship Details

**Program:** Datheon Internship Training

**Task:** Document Q&A Assistant with RAG & Vector Embeddings

**Domain:** Generative AI, Python and Natural Language Processing

## Author

Akash

Artificial Intelligence & Data Science Engineering Student

---

Developed as a hands-on Generative AI learning project during Datheon internship training.