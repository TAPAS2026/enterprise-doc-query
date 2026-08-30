import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))


import streamlit as st
import logging
from rag_pipeline.pipeline import RAGPipeline
from vectorstore.store import VectorStore
from agents.agent import Agent
from ingestion.pdf_loader import load_pdf
from ingestion.csv_loader import load_csv
from ingestion.ingest import DocumentIngestor

# 🔹 Configure logging
logging.basicConfig(
    filename="app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# Set wide layout for dashboard
st.set_page_config(layout="wide")

# Title
st.markdown("📊Enterprise Knowledge Dashboard")

# Two-column layout
col1, col2 = st.columns(2)

with col1:
    st.subheader("📂 Upload Documents")
    uploaded_file = st.file_uploader("Upload PDF/TXT/CSV/XLSX", type=["pdf","txt","csv","xlsx"])
    if uploaded_file:
        st.success(f"Uploaded file: {uploaded_file.name}")
        logging.info(f"File uploaded: {uploaded_file.name}")

with col2:
    st.subheader("❓ Ask Questions")
    query = st.text_input("Enter your query")
    if st.button("Submit"):
      rag_pipeline = RAGPipeline(collection_name="documents")
      agent = Agent(rag_pipeline)
      response = agent.run(query)
    # Answer section
      st.markdown("🤖Answer")
      st.write(response)

# Logs section
st.markdown("---")
st.subheader("📜 System Logs")
try:
    with open("app.log", "r", encoding="utf-8") as f:
        logs = f.readlines()
    st.text_area("Last 20 log entries", "".join(logs[-20:]), height=200)
except FileNotFoundError:
    st.info("No logs yet. Submit a query to generate logs.")
