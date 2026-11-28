
import hashlib
import streamlit as st

from rag_backend import initialize_rag, stream_answer
from pdf_upload import create_pdf_index


# Step 1: Configure Streamlit
st.set_page_config(
    page_title="Document AI Chatbot",
    page_icon="📚",
    layout="centered"
)

st.title("📚 Document AI Chatbot")
st.caption("Datheon Internship - Task 4 | Gemini + RAG")


# Step 2: Load the original Task 2 database
@st.cache_resource
def load_rag():
    return initialize_rag()


try:
    client, default_db = load_rag()
except Exception as error:
    st.error(f"RAG setup failed: {error}")
    st.stop()


# Step 3: Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []

if "uploaded_store" not in st.session_state:
    st.session_state.uploaded_store = None

if "uploaded_hash" not in st.session_state:
    st.session_state.uploaded_hash = None

if "pdf_info" not in st.session_state:
    st.session_state.pdf_info = None


# Step 4: Function to remove previous upload
def remove_uploaded_index():
    old_store = st.session_state.uploaded_store

    if old_store is not None:
        old_store.delete_collection()

    st.session_state.uploaded_store = None
    st.session_state.uploaded_hash = None
    st.session_state.pdf_info = None


# Step 5: Sidebar
with st.sidebar:
    st.header("Document Settings")

    if default_db is not None:
        st.success("Original Task 2 database connected!")
    else:
        st.info("Upload a PDF to start chatting.")

    uploaded_pdf = st.file_uploader(
        "Upload a PDF",
        type=["pdf"],
        max_upload_size=10
    )


# Step 6: Process an uploaded PDF
if uploaded_pdf is not None:

    pdf_bytes = uploaded_pdf.getvalue()

    # Identify uploaded content by its hash
    pdf_hash = hashlib.sha256(pdf_bytes).hexdigest()

    # Only index when the PDF changes
    if st.session_state.uploaded_hash != pdf_hash:

        try:
            with st.spinner("Processing uploaded PDF..."):

                new_store, pages, chunks = create_pdf_index(
                    pdf_bytes,
                    uploaded_pdf.name
                )

            # Remove previous temporary collection
            remove_uploaded_index()

            st.session_state.uploaded_store = new_store
            st.session_state.uploaded_hash = pdf_hash

            st.session_state.pdf_info = {
                "name": uploaded_pdf.name,
                "pages": pages,
                "chunks": chunks
            }

            # Clear history when document changes
            st.session_state.messages = []

        except Exception as error:
            st.error(f"PDF processing failed: {error}")
            st.stop()

else:
    # Return to original database when upload is removed
    if st.session_state.uploaded_store is not None:
        remove_uploaded_index()
        st.session_state.messages = []


# Step 7: Choose which database to search
if st.session_state.uploaded_store is not None:
    active_db = st.session_state.uploaded_store
else:
    active_db = default_db


# Step 8: Display sidebar information
with st.sidebar:

    if st.session_state.pdf_info:
        info = st.session_state.pdf_info

        st.success("Uploaded PDF ready!")
        st.write("File:", info["name"])
        st.write("Pages:", info["pages"])
        st.write("Chunks:", info["chunks"])

    else:
        if default_db is not None:
            st.info("Using the original Task 2 PDF database.")
        else:
            st.info("No default document. Upload a PDF.")

    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()


# Step 9: Display previous messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

        if message.get("sources"):
            with st.expander("PDF Sources"):
                for source in message["sources"]:
                    st.write(source)


# Step 10: Accept user question
question = st.chat_input(
    "Ask a question about your PDF...",
    disabled=active_db is None
)

if question:

    # Capture previous messages for conversation memory
    chat_history = st.session_state.messages[-6:].copy()

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    # Step 11: Generate answer using selected PDF database
    
    # Generate and stream the AI response
    with st.chat_message("assistant"):

        try:
            # Retrieve PDF context and resolve follow-ups
            with st.spinner("Searching your PDF..."):

                response_stream, sources = stream_answer(
                    question,
                    client,
                    active_db,
                    chat_history
                )

            # Display Gemini response progressively
            answer = st.write_stream(response_stream)

            if not isinstance(answer, str) or not answer.strip():
                st.warning("Gemini returned an empty response.")

            else:
                # Display retrieved PDF sources
                if sources:
                    with st.expander("PDF Sources"):
                        for source in sources:
                            st.write(source)

                # Save complete response to chat history
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer,
                    "sources": sources
                })

        except Exception as error:
            st.error("Failed to generate the response.")
            st.write(str(error))
