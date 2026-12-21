# Hybrid RAG Assistant — Invest Telangana Global Summit 2026

## Project structure

```text
project/
├── app.py
├── requirements.txt
├── .env
├── data/
│   └── Invest Telangana Global Summit 2026 Report.pdf
├── .vectorstore/             # generated locally; do not commit
└── src/
    ├── __init__.py
    ├── ingest.py
    └── retrieval.py
```

## Setup (Windows PowerShell)

```powershell
# Activate the existing virtual environment
.\.venv\Scripts\Activate.ps1

# Install dependencies
python -m pip install -r requirements.txt

# Copy .env.example to .env, then add your Google Gemini API key
Copy-Item .env.example .env

# Build the index
python -m src.ingest

# Start Streamlit
python -m streamlit run app.py
```

If PowerShell blocks activation, use the virtual environment interpreter directly:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m src.ingest
.\.venv\Scripts\python.exe -m streamlit run app.py
```

## Pipeline

1. **Ingestion:** PyPDFLoader reads the report PDF.
2. **Fixed chunking:** CharacterTextSplitter creates 1,000-character chunks with 150-character overlap.
3. **Embedding and indexing:** Gemini embeddings are stored in a local FAISS vector index.
4. **Hybrid retrieval:** FAISS semantic search and BM25 keyword search each retrieve candidates. Reciprocal Rank Fusion combines their rankings.
5. **Generation:** Gemini answers using retrieved text only and reports PDF page references.
6. **UI:** Streamlit provides a chat interface and a button to rebuild the index.

## Security notes

- Keep `.env` out of Git; never commit API keys.
- The FAISS index is generated locally. Its LangChain persistence format includes a pickle file, so only load an index created by this trusted application. Do not replace `.vectorstore` with files from an unknown source.
- Validate the PDF source and do not accept arbitrary serialized indexes from users.
