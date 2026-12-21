"""Load the Summit PDF, create fixed-size chunks, and build a FAISS index."""
import json
import shutil
from pathlib import Path

from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_community.vectorstores import FAISS
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_text_splitters import CharacterTextSplitter

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
INDEX_DIR = ROOT / ".vectorstore"
CHUNKS_FILE = INDEX_DIR / "chunks.json"
PDF_NAME = "Invest Telangana Global Summit 2026 Report.pdf"


def main():
    load_dotenv(ROOT / ".env")
    pdf_path = DATA_DIR / PDF_NAME

    if not pdf_path.is_file():
        raise FileNotFoundError(
            f"PDF not found: {pdf_path}. Put the Summit report inside the data folder."
        )

    try:
        loader = PyPDFLoader(str(pdf_path))
        pages = loader.load()
    except Exception as exc:
        raise RuntimeError(f"Could not read the PDF: {exc}") from exc

    if not pages or not any(page.page_content.strip() for page in pages):
        raise ValueError("The PDF contains no extractable text.")

    # Fixed chunking: every chunk uses the same maximum character size.
    splitter = CharacterTextSplitter(
        separator=" ",
        chunk_size=1000,
        chunk_overlap=150,
        length_function=len,
    )
    chunks = splitter.split_documents(pages)

    if not chunks:
        raise ValueError("No chunks were created from the PDF.")

    api_key = __import__("os").getenv("GOOGLE_API_KEY")
    if not api_key:
        raise EnvironmentError("GOOGLE_API_KEY is missing. Add it to your .env file.")

    model_name = __import__("os").getenv(
        "EMBEDDING_MODEL", "gemini-embedding-001"
    )
    embeddings = GoogleGenerativeAIEmbeddings(model=model_name)

    # Rebuild the index from scratch to avoid mixing old and new document versions.
    
# Create the index directory if it does not exist.
    INDEX_DIR.mkdir(parents=True, exist_ok=True)


    try:
        vectorstore = FAISS.from_documents(chunks, embeddings)
        # FAISS LangChain persistence includes a pickle file. Only load indexes
        # created locally by this application; never load an untrusted index.
        vectorstore.save_local(str(INDEX_DIR))
    except Exception as exc:
        raise RuntimeError(f"Could not create the vector index: {exc}") from exc

    serializable_chunks = [
        {"page_content": doc.page_content, "metadata": doc.metadata}
        for doc in chunks
    ]
    CHUNKS_FILE.write_text(
        json.dumps(serializable_chunks, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    print(f"PDF pages loaded: {len(pages)}")
    print(f"Fixed-size chunks created: {len(chunks)}")
    print(f"FAISS index saved to: {INDEX_DIR}")


if __name__ == "__main__":
    main()
