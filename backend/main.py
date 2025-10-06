from fastapi import FastAPI, File, UploadFile, Form
from fastapi.middleware.cors import CORSMiddleware
from backend.services.rag_pipeline import RagPipeline
from backend.services.utils import save_uploaded_file
import os

# Initialize FastAPI app
app = FastAPI(title="LocalDocs RAG Assistant", version="1.0")

# Allow CORS for frontend (Streamlit)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app = FastAPI()
rag_pipeline = RagPipeline()

os.makedirs("uploaded_docs", exist_ok=True)

@app.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    file_path = f"./uploaded_docs/{file.filename}"
    with open(file_path, "wb") as f:
        f.write(await file.read())
    rag_pipeline.index_document(file_path)
    return {"message": f"✅ {file.filename} processed successfully!"}



from pydantic import BaseModel

class QueryRequest(BaseModel):
    question: str  # match frontend key name

@app.post("/ask")
async def ask_question(request: QueryRequest):
    """
    Endpoint to handle user queries over uploaded documents.
    """
    try:
        answer = rag_pipeline.query(request.question)
        return {"answer": answer}
    except Exception as e:
        return {"error": str(e)}
