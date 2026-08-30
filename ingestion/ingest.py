from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

from vectorstore.store import VectorStore


class DocumentIngestor:

    def __init__(self):

        self.embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2",
            model_kwargs={"device": "cpu"},
            encode_kwargs={"normalize_embeddings": True}
        )

        self.vector_store = VectorStore()

        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=500,
            chunk_overlap=50
        )

    def add_text(self, text, document_id):

        chunks = self.text_splitter.split_text(text)

        for index, chunk in enumerate(chunks):

            embedding = self.embeddings.embed_query(chunk)

            chunk_id = f"{document_id}_{index}"

            self.vector_store.add_document(
                doc_id=chunk_id,
                text=chunk,
                embedding=embedding
            )

        return len(chunks)