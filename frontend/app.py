import streamlit as st
import requests
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Backend API endpoint
BACKEND_URL = os.getenv("BACKEND_URL", "http://localhost:8000")

st.set_page_config(page_title="LocalDocs RAG Assistant", layout="wide")
st.title("📄 LocalDocs RAG Assistant")
st.write("Upload your local documents and ask questions powered by an LLM (via Groq Cloud).")

# Sidebar for PDF upload
st.sidebar.header("📁 Document Upload")
uploaded_files = st.sidebar.file_uploader("Upload PDF files", type=["pdf"], accept_multiple_files=True)

if uploaded_files:
    st.sidebar.success(f"{len(uploaded_files)} file(s) selected.")
    if st.sidebar.button("Process Documents"):
        with st.spinner("Processing documents..."):
            for uploaded_file in uploaded_files:
                files = {"file": (uploaded_file.name, uploaded_file.getvalue(), "application/pdf")}
                try:
                    response = requests.post(f"{BACKEND_URL}/upload", files=files)
                    if response.status_code == 200:
                        st.sidebar.success(f"✅ {uploaded_file.name} processed successfully!")
                    else:
                        st.sidebar.error(f"❌ Failed to process {uploaded_file.name}. ({response.status_code})")
                except Exception as e:
                    st.sidebar.error(f"Error processing {uploaded_file.name}: {e}")

# Main Q&A area
st.subheader("💬 Ask a Question")
question = st.text_input("Enter your question:")

if st.button("Ask"):
    if not question.strip():
        st.warning("Please enter a question.")
    else:
        with st.spinner("Fetching answer..."):
            try:
                #response = requests.post(f"{BACKEND_URL}/ask", json={"question": question})
                response = requests.post(f"{BACKEND_URL}/ask", json={"question": question})
                if response.status_code == 200:
                    answer = response.json().get("answer", "No answer returned.")
                    st.markdown("### 🧠 Answer:")
                    st.write(answer)
                else:
                    st.error(f"❌ Failed to get a response (status {response.status_code}).")
            except Exception as e:
                st.error(f"Error: {e}")

st.markdown("---")
st.caption("Built with ❤️ using Streamlit, FastAPI, LangChain, and Groq Cloud.")
