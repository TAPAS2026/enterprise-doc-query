
# rag_pipeline/pipeline.py

from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_community.llms import Ollama
from langchain_classic.chains import RetrievalQA



class RAGPipeline:
   
    def __init__(self, collection_name="documents", top_k=5):

        # Embeddings
        self.embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )

        # Chroma Vector Store
        self.vectorstore = Chroma(
            collection_name=collection_name,
            embedding_function=self.embeddings,
            persist_directory="./chroma"
        )

        # Ollama
        self.llm = Ollama(
            base_url="http://localhost:11434",
            model="llama3.2"
        )

        # Retriever
        retriever = self.vectorstore.as_retriever(
            search_kwargs={"k": top_k}
        )

        # Retrieval QA
        self.qa = RetrievalQA.from_chain_type(
            llm=self.llm,
            retriever=retriever,
            chain_type="stuff"
        )

    def load_documents(self, docs):
        self.vectorstore.add_documents(docs)

    def run(self, query: str) -> str:
        result = self.qa.invoke({"query": query})

        return result["result"]