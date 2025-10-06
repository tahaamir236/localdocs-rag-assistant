import os
from langchain.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_groq import ChatGroq
from langchain.chains import ConversationalRetrievalChain
from dotenv import load_dotenv

load_dotenv()

class RagPipeline:
    """
    Handles complete Retrieval-Augmented Generation (RAG) flow:
    1. Load & chunk documents
    2. Embed and store in Chroma
    3. Retrieve relevant chunks
    4. Generate answer using Groq-hosted LLM
    """

    def __init__(self):
        self.persist_dir = "./chroma_store"
        os.makedirs(self.persist_dir, exist_ok=True)

        # Initialize embeddings and vectorstore
        self.embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
        self.vectorstore = Chroma(embedding_function=self.embeddings, persist_directory=self.persist_dir)

        # Initialize Groq LLM
        self.llm = ChatGroq(
            groq_api_key=os.getenv("GROQ_API_KEY"),
            model="llama-3.1-8b-instant"
        )

        self.qa_chain = None

    def index_document(self, file_path: str):
        """
        Loads a PDF, splits text into chunks, and stores embeddings.
        """
        loader = PyPDFLoader(file_path)
        documents = loader.load()

        splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
        chunks = splitter.split_documents(documents)

        self.vectorstore.add_documents(chunks)
        self.vectorstore.persist()

        retriever = self.vectorstore.as_retriever(search_kwargs={"k": 3})
        self.qa_chain = ConversationalRetrievalChain.from_llm(
            llm=self.llm,
            retriever=retriever
        )

    def query(self, question):
        if not self.qa_chain:
            return "No document loaded."

        try:
            result = self.qa_chain.invoke({
                "question": question,
                "chat_history": []  # empty if not using multi-turn chat
            })
            print("🔍 QA Chain Raw Output:", result)
            return result.get("result") or result.get("answer") or "No answer returned."
        except Exception as e:
            return f"Error while querying: {str(e)}"
