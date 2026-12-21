# Hybrid RAG Assistant – Invest Telangana Global Summit 2026

## 1. Introduction

The **Hybrid RAG Assistant** is an AI-powered question-answering application developed using Retrieval-Augmented Generation (RAG).

The project uses the Invest Telangana Global Summit 2026 Report as its reference document. Users can ask questions about the summit and receive relevant answers based on the information available in the PDF.

The system combines two retrieval techniques, FAISS and BM25, to improve the retrieval of relevant information. Google Gemini is used to generate answers using the retrieved document content.

## 2. Project Objectives

- Develop a document-based question-answering system.
- Implement a PDF data ingestion pipeline.
- Apply fixed-size text chunking.
- Generate text embeddings using Google Gemini.
- Implement semantic search using FAISS.
- Implement keyword-based search using BM25.
- Combine retrieval results using Reciprocal Rank Fusion (RRF).
- Generate context-based answers using Google Gemini.
- Build an interactive application using Streamlit.

## 3. Technologies and Libraries Used

| Technology / Library | Purpose |
|---|---|
| Python | Main programming language |
| LangChain | RAG application framework |
| PyPDF | PDF document processing |
| CharacterTextSplitter | Fixed-size text chunking |
| Google Gemini Embeddings | Convert text into numerical vectors |
| FAISS | Semantic similarity search |
| BM25 | Keyword-based retrieval |
| Reciprocal Rank Fusion | Combine retrieval rankings |
| Google Gemini LLM | Generate answers |
| Streamlit | Web application interface |
| Python-dotenv | Manage environment variables |

## 4. Project Structure

```text
Hybrid-RAG-Assistant/
│
├── app.py
├── requirements.txt
├── README.md
├── .env
├── .gitignore
│
├── data/
│   └── Invest Telangana Global Summit 2026 Report.pdf
│
├── .vectorstore/
│   ├── index.faiss
│   ├── index.pkl
│   └── chunks.json
│
└── src/
    ├── __init__.py
    ├── ingest.py
    └── retrieval.py
```

## 5. System Architecture

The application follows a Hybrid Retrieval-Augmented Generation architecture.

### Overall Workflow

1. Load the Invest Telangana Global Summit 2026 PDF report.
2. Extract text from the PDF.
3. Split the extracted text into fixed-size chunks.
4. Generate embeddings using Google Gemini.
5. Store the embeddings in the FAISS vector database.
6. Perform semantic retrieval using FAISS.
7. Perform keyword retrieval using BM25.
8. Combine the retrieval results using Reciprocal Rank Fusion.
9. Pass the relevant document chunks to Google Gemini.
10. Generate an answer based on the retrieved context.
11. Display the answer through the Streamlit application.

## 6. Implementation

### 6.1 Data Ingestion Pipeline

The `ingest.py` file implements the document ingestion process.

- Loads the PDF using PyPDFLoader.
- Extracts text from the report.
- Splits the document into fixed-size chunks.
- Uses a chunk size of 1,000 characters.
- Uses a chunk overlap of 150 characters.
- Generates embeddings using Google Gemini.
- Stores the generated embeddings in FAISS.

### 6.2 Vector Database – FAISS

FAISS is used for semantic similarity search.

It converts the document chunks into numerical vectors and retrieves relevant chunks based on the similarity between the question and the stored document embeddings.

### 6.3 Keyword Retrieval – BM25

BM25 is a keyword-based information retrieval algorithm.

It identifies relevant document chunks by matching important words in the user's question with words in the stored documents.

### 6.4 Hybrid Retrieval

The project combines FAISS and BM25 to perform hybrid retrieval.

- FAISS retrieves information based on semantic meaning.
- BM25 retrieves information based on keyword matching.

Both retrieval methods produce ranked results.

### 6.5 Reciprocal Rank Fusion (RRF)

Reciprocal Rank Fusion combines the rankings obtained from FAISS and BM25.

It assigns scores to retrieved documents based on their positions in the individual result lists and ranks the combined results.

This helps identify relevant document chunks from both retrieval methods.

### 6.6 Answer Generation

Google Gemini is used as the Large Language Model (LLM).

The retrieved document chunks are passed as context to Gemini, which generates an answer based on the available report information.

The application instructs the model not to invent information when the answer is unavailable in the retrieved context.

### 6.7 Streamlit Application

The `app.py` file provides the user interface.

Users can:

- Enter questions about the summit.
- Submit questions through the application.
- Retrieve relevant information.
- View AI-generated answers.

## 7. Installation and Setup

### Prerequisites

- Python 3.10 or later
- Visual Studio Code
- Google Gemini API key
- Git

### Step 1: Clone the Repository

```bash
git clone https://github.com/GPoornaSekhar/Hybrid-RAG-Assistant-for-Invest-Telangana-Global-Summit-2026.git
```

### Step 2: Navigate to the Project Folder

```bash
cd Hybrid-RAG-Assistant-for-Invest-Telangana-Global-Summit-2026
```

### Step 3: Create a Virtual Environment

```powershell
py -m venv .venv
```

### Step 4: Activate the Virtual Environment

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 5: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 6: Configure the Gemini API Key

Create a `.env` file in the project root directory.

Add the following:

```env
GOOGLE_API_KEY=your_google_gemini_api_key
```

Replace the placeholder with your actual API key.

### Step 7: Add the Reference PDF

Place the Invest Telangana Global Summit 2026 Report PDF inside the `data` folder.

Use the filename expected by `src/ingest.py`.

## 8. Running the Application

### Step 1: Run the Ingestion Pipeline

```bash
python -m src.ingest
```

This processes the PDF, creates text chunks, generates embeddings and builds the FAISS index.

### Step 2: Start the Streamlit Application

```bash
python -m streamlit run app.py
```

### Step 3: Ask Questions

Open the local Streamlit URL displayed in the terminal.

Enter a question related to the Invest Telangana Global Summit 2026 report and submit it to receive an answer.

## 9. Results

The project implements a working document-based Hybrid RAG workflow.

The ingestion pipeline successfully processes the reference PDF, creates fixed-size text chunks and generates a local FAISS vector index.

The retrieval pipeline combines semantic search using FAISS and keyword-based search using BM25 through Reciprocal Rank Fusion.

The retrieved information is passed to Google Gemini to generate context-based answers.

The Streamlit interface allows users to interact with the system and ask questions about the summit report.

## 10. Advantages

- Combines semantic and keyword-based retrieval.
- Improves document retrieval by using two complementary search methods.
- Uses a local FAISS index for vector storage.
- Generates answers based on the reference document.
- Provides an interactive and user-friendly interface.
- Uses a modular project structure.

## 11. Security Considerations

- Store API keys in the `.env` file.
- Never upload `.env` or expose API keys on GitHub.
- Keep the `.vectorstore` directory out of Git when it is not necessary to share generated indexes.
- Only load trusted FAISS index files because the LangChain persistence format includes pickle data.
- Do not upload confidential PDF documents or derived data without permission.

## 12. Future Enhancements

- Support multiple PDF documents.
- Add chat history and conversational memory.
- Improve retrieval using reranking techniques.
- Add source citations with page numbers.
- Support additional document formats.
- Improve the Streamlit interface.

## 13. Conclusion

The Hybrid RAG Assistant demonstrates how Retrieval-Augmented Generation can be used to build a document-based question-answering application.

By combining FAISS semantic retrieval, BM25 keyword retrieval and Reciprocal Rank Fusion, the system retrieves relevant information from the Invest Telangana Global Summit 2026 report.

Google Gemini generates context-based responses, while Streamlit provides an interactive interface.

The project demonstrates practical implementation of document processing, embeddings, vector databases, information retrieval, Large Language Models and Generative AI.

---

**Developed using:** Python, LangChain, Google Gemini, FAISS, BM25 and Streamlit.
