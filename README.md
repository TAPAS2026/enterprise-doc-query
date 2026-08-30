<<<<<<< HEAD
# enterprise-doc-query
=======
## Project structer
Enterprise_Knowledge_Dashboard/
├── requirements.txt
├── .env
├── config/
│   └── config.py
├── rag_pipeline/
│   ├── pipeline.py
│   └── agent.py
├── vectorstore/
│   └── store.py
├── ingestion/
│   ├── pdf_loader.py
│   ├── csv_loader.py
│   └── ingest.py
└── ui/
    └── interface.py
    
## Enterprise Knowledge Dashboard
An interactive Streamlit-based application for **document ingestion and knowledge retrieval  Upload enterprise documents (PDF, TXT, CSV, XLSX) and query them using an AI-powered RAG (Retrieval-Augmented Generation) pipeline.  
The dashboard provides validated responses and system logs for transparency.

## Project Overview
The Enterprise Knowledge Dashboard enables organizations to:
- 📂 Upload internal documents (policies, handbooks, reports).
- ❓ Ask natural language questions about the uploaded content.
- 🤖 Get AI-generated validated responses.
- 📜 Review system logs for traceability.
This project demonstrates how **RAG pipelines** can be integrated with a user-friendly interface for enterprise knowledge management.
### 1. Clone the Repository
```bash
git clone https://github.com/your-username/enterprise-knowledge-dashboard.git
cd enterprise-knowledge-dashboard

```bash
python -m venv .venv
.venv\Scripts\activate      # Windows
pip install -r requirements.txt
streamlit run ui/interface.py #Run the Application

### Usage Guide
Step 1: Upload Documents
Navigate to the Upload Documents section.
Supported formats: PDF, TXT, CSV, XLSX.
Example: Upload DKT-Employee-Handbook-12.23.pdf.
Step 2: Ask Questions
Enter your query in the Ask Questions text box.
Example: What is leaves policy?
Click Submit to get an AI-generated response.
Step 3: View Responses
Responses appear under the Answer section
>>>>>>> master
