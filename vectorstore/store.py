from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma


class VectorStore:

    def __init__(self):
        self.embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )

        self.vectorstore = Chroma(
            persist_directory="./chroma_db",
            embedding_function=self.embeddings
        )

    def add_documents(self, documents):
        self.vectorstore.add_documents(documents)

    def similarity_search(self, query, k=4):
        return self.vectorstore.similarity_search(query, k=k)