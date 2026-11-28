# 📚 Document AI Chatbot — Gemini + RAG

### Datheon Internship | Task 4

An interactive AI-powered document question-answering application built with **Python, Streamlit, Google Gemini, LangChain, and ChromaDB**.

The application allows users to upload PDF documents, ask questions, and receive context-aware answers based on the information retrieved from those documents.

## Features

- Interactive chatbot interface built using Streamlit
- PDF document upload and text extraction
- Document chunking and vector embedding generation
- Semantic search using ChromaDB
- Gemini-powered RAG question answering
- Real-time AI response streaming
- Conversation memory for follow-up questions
- PDF source references and page numbers
- Session-based chat history
- Clear Chat functionality
- Optional integration with an existing ChromaDB database

## Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Core programming language |
| Streamlit | Interactive web interface |
| Google Gemini API | AI response generation |
| LangChain | Text processing and RAG components |
| ChromaDB | Vector database |
| Gemini Embeddings | Semantic text embeddings |
| PyPDF | PDF text extraction |

## System Architecture

```text
PDF Upload
    |
    v
Text Extraction
    |
    v
Document Chunking
    |
    v
Gemini Embeddings
    |
    v
ChromaDB Vector Storage
    |
    v
User Question + Conversation History
    |
    v
History-Aware Semantic Retrieval
    |
    v
Gemini Response Streaming
    |
    v
Answer + PDF Source References
```

## Installation

### 1. Create a virtual environment

```bash
python -m venv .venv
```

### 2. Activate it (Windows)

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure the Gemini API key

Copy `.env.example` to `.env` and add your Gemini API key.

An existing ChromaDB database is optional.

### 5. Run the application

```bash
python -m streamlit run app.py
```

Open `http://localhost:8501`.

## How to Use

1. Open the Streamlit application.
2. Upload a text-based PDF document.
3. Allow the application to create its vector index.
4. Ask questions about the PDF.
5. Read the AI-generated responses and inspect the PDF source references.
6. Ask follow-up questions or clear the conversation.

## Limitations

- Scanned PDFs may require OCR.
- The Gemini API is subject to usage quotas.
- Uploaded PDF indexes and chat history are temporary.
- Generated answers and source references require verification.
- The application is intended as a learning and demonstration project.

## Future Improvements

- Permanent document storage
- Multiple PDF document support
- Better retrieval evaluation
- User authentication
- Downloadable chat history
- Cloud deployment

## Internship Information

**Program:** Datheon Internship Training

**Task:** Interactive Full-Stack AI Chatbot with Streamlit

**Domain:** Generative AI / RAG / Python Development

## Author

Akash

Artificial Intelligence & Data Science Engineering Student

---

Built as part of a hands-on Generative AI learning project during Datheon internship training.