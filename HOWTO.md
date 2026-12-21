# HOWTO – Build and Run the Hybrid RAG Assistant

This guide explains how to set up, ingest the Invest Telangana Global Summit 2026 report,
and run the Hybrid RAG Assistant.

## 1. Install the required software

- Install Python 3.10 or later.
- Install Visual Studio Code.
- Open the project folder in VS Code.

## 2. Add the source PDF

1. Open the `data` folder.
2. Copy your PDF report into it.
3. Rename the PDF exactly as:

   `Invest Telangana Global Summit 2026 Report.pdf`

## 3. Create a virtual environment

Open the VS Code terminal (PowerShell) in the main project folder and run:

```powershell
py -m venv .venv
```

Activate it:

```powershell
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, use this command for the current terminal session:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## 4. Install project libraries

Run:

```powershell
python -m pip install -r requirements.txt
```

This installs Streamlit, LangChain integrations, FAISS, BM25, PDF loading,
Google Gemini integration, and environment-variable support.

## 5. Configure the Gemini API key

1. In the main project folder, create a file named `.env`.
2. Add your Google Gemini API key:

```env
GOOGLE_API_KEY=your_actual_google_gemini_api_key
```

3. Save the file.

Keep `.env` private. Do not upload it to GitHub or share screenshots containing the key.
The `.env.example` file is only a template; do not put a real key in it.

## 6. Ingest the PDF report

Run this command from the main project folder:

```powershell
python -m src.ingest
```

The ingestion script:
1. Loads the PDF.
2. Splits its text into fixed-size chunks (1000 characters with 150-character overlap).
3. Creates vector embeddings using Gemini.
4. Saves the FAISS index in `.vectorstore`.

Run ingestion again if you replace or update the PDF.

## 7. Start the Streamlit application

Run:

```powershell
streamlit run app.py
```

Streamlit will show a local address, usually `http://localhost:8501`.
Open that address in your browser.

## 8. Ask questions

1. Enter a question about the summit report in the text box.
2. Select **Get Answer**.
3. The application retrieves relevant text and asks Gemini to generate an answer grounded in that text.

## 9. Understand the hybrid retrieval process

- **FAISS:** semantic search; finds text with a similar meaning.
- **BM25:** keyword search; finds text that shares important words with the question.
- **RRF (Reciprocal Rank Fusion):** combines the ranked results from FAISS and BM25.
- **Gemini:** generates an answer using the retrieved report content.
- **Streamlit:** provides the web interface.

Overall flow:

PDF → fixed-size chunks → Gemini embeddings → FAISS + BM25 → RRF → Gemini answer → Streamlit.

## 10. Upload the project to GitHub safely

Before uploading:
1. Check that `.env` is ignored by `.gitignore`.
2. Do not upload your API key, `.venv`, or `.vectorstore`.
3. The PDF is ignored by the supplied `.gitignore`; only upload it if you have permission and intend to make it public.
4. Check staged files before committing:

```powershell
git status
```

Then commit and push:

```powershell
git add .
git commit -m "Add Hybrid RAG Assistant project"
git branch -M main
git push -u origin main
```

## Troubleshooting

- **PDF not found:** check the filename and make sure it is inside `data`.
- **API key missing:** check that `.env` is in the project root and the variable is named `GOOGLE_API_KEY`.
- **Vector index not found:** run `python -m src.ingest` before starting queries.
- **Gemini model unavailable or quota error:** check the model access and quota for your Google AI API account. The model names in the Python files may need to be changed to models available to your account.
- **PowerShell activation blocked:** use the process-scoped execution-policy commands in Step 3.

