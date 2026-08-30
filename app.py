import os
import streamlit as st

from ingestion.pdf_loader import load_pdf
from ingestion.csv_loader import load_csv
from ingestion.ingest import DocumentIngestor
from rag_pipeline.pipeline import RAGPipeline


st.set_page_config(
    page_title="Enterprise Doc Query",
    page_icon="📄",
    layout="wide"
)


st.title("📄 Enterprise Document Query")

st.write(
    "Upload PDF/CSV documents and ask questions "
    "using local AI."
)


# Cache the ingestion object
@st.cache_resource
def get_ingestor():

    return DocumentIngestor()


# Cache the RAG pipeline
@st.cache_resource
def get_pipeline():

    return RAGPipeline()


ingestor = get_ingestor()


# ------------------------------------------------
# Upload documents
# ------------------------------------------------

st.sidebar.header("Upload Documents")

uploaded_files = st.sidebar.file_uploader(
    "Upload PDF or CSV",
    type=["pdf", "csv"],
    accept_multiple_files=True
)


if uploaded_files:

    for uploaded_file in uploaded_files:

        file_path = os.path.join(
            ".",
            uploaded_file.name
        )

        with open(file_path, "wb") as file:

            file.write(
                uploaded_file.getbuffer()
            )

        try:

            if uploaded_file.name.lower().endswith(".pdf"):

                text = load_pdf(file_path)

            elif uploaded_file.name.lower().endswith(".csv"):

                text = load_csv(file_path)

            else:

                st.error(
                    f"Unsupported file: "
                    f"{uploaded_file.name}"
                )

                continue

            if not text.strip():

                st.warning(
                    f"No text found in "
                    f"{uploaded_file.name}"
                )

                continue

            chunk_count = ingestor.add_document(
                text=text,
                document_id=uploaded_file.name
            )

            st.sidebar.success(
                f"{uploaded_file.name}: "
                f"{chunk_count} chunks added"
            )

        except Exception as e:

            st.sidebar.error(
                f"Error processing "
                f"{uploaded_file.name}: {e}"
            )


# ------------------------------------------------
# Ask question
# ------------------------------------------------

st.header("Ask a Question")

query = st.text_input(
    "Enter your question",
    placeholder="Example: What is the leave policy?"
)


if st.button("🔍 Ask"):

    if not query.strip():

        st.warning(
            "Please enter a question."
        )

    else:

        with st.spinner(
            "Searching documents and generating answer..."
        ):

            try:

                pipeline = get_pipeline()

                response = pipeline.run(query)

                st.subheader("Answer")

                st.write(response)

            except Exception as e:

                st.error(
                    f"Error: {e}"
                )


# ------------------------------------------------
# Information
# ------------------------------------------------

st.divider()

st.caption(
    "Embeddings: HuggingFace "
    "| Vector DB: ChromaDB "
    "| LLM: Ollama "
    "| No OpenAI API required"
)