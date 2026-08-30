# tests/test_agent.py
import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import pytest
from rag_pipeline.pipeline import RAGPipeline
from agents.agent import Agent
from langchain.schema import Document

@pytest.fixture
def pipeline():
    # Initialize pipeline with Ollama + HuggingFace
    return RAGPipeline()

@pytest.fixture
def agent(pipeline):
    return Agent(pipeline)

def test_document_upload(pipeline):
    # Simulate uploading a document
    docs = [Document(page_content="Employees are entitled to 20 days of annual leave.")]
    pipeline.load_documents(docs)

    # Check vectorstore has data
    results = pipeline.vectorstore.similarity_search("leave policy")
    assert len(results) > 0

def test_query_answer(agent, pipeline):
    # Upload docs first
    docs = [Document(page_content="Employees are entitled to 20 days of annual leave.")]
    pipeline.load_documents(docs)

    # Run query
    answer = agent.run("What is the company's leave policy?")
    assert "20 days" in answer

def test_no_documents(agent):
    # Query without uploading docs
    answer = agent.run("What is the company's leave policy?")
    assert "Error" in answer
