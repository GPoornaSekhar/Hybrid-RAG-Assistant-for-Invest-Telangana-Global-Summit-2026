"""Streamlit interface for the Invest Telangana Hybrid RAG Assistant."""
import streamlit as st
from src.ingest import main as ingest_documents
from src.retrieval import answer_question, load_resources

st.set_page_config(page_title="Invest Telangana RAG Assistant", page_icon="🏢")
st.title("Invest Telangana Global Summit 2026")
st.caption("Ask questions about the Summit report using hybrid RAG.")

with st.sidebar:
    st.header("Document index")
    st.write("Source: data/Invest Telangana Global Summit 2026 Report.pdf")
    if st.button("Build / Refresh Index", type="primary"):
        with st.spinner("Reading PDF, creating chunks and building FAISS index..."):
            try:
                ingest_documents()
                st.success("Index created successfully.")
                st.session_state.pop("rag_resources", None)
            except Exception as exc:
                st.error(f"Ingestion failed: {exc}")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if message.get("sources"):
            with st.expander("Retrieved sources"):
                for source in message["sources"]:
                    st.write(f"PDF page {source['page']}: {source['preview']}...")

question = st.chat_input("Ask something about the Invest Telangana Summit report...")
if question:
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Searching the report and preparing an answer..."):
            try:
                if "rag_resources" not in st.session_state:
                    st.session_state.rag_resources = load_resources()
                vectorstore, bm25 = st.session_state.rag_resources
                answer, sources = answer_question(question, vectorstore, bm25)
                st.markdown(answer)
                with st.expander("Retrieved sources"):
                    for source in sources:
                        st.write(f"PDF page {source['page']}: {source['preview']}...")
                st.session_state.messages.append({
                    "role": "assistant", "content": answer, "sources": sources
                })
            except Exception as exc:
                error_message = (
                    f"{exc}\n\nIf the index has not been built yet, click "
                    "'Build / Refresh Index' in the sidebar."
                )
                st.error(error_message)
                st.session_state.messages.append({
                    "role": "assistant", "content": error_message
                })
