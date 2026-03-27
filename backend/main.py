from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from fastapi import UploadFile, File
import os
import shutil

from backend.ingest import extract_text
from backend.rag import (
    chunk_pages,
    build_indexes,
    hybrid_search
)
from backend.llm import answer_from_context


app = FastAPI(title="Secure Offline RAG")

# 🔥 REQUIRED FOR FRONTEND CONNECTION
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# -------------------------
# Global in-memory state
# (hackathon-safe)
# -------------------------
chunks = []
faiss_index = None
bm25 = None
embeddings = None


# -------------------------
# Request Models
# -------------------------
class LoadRequest(BaseModel):
    path: str


class AskRequest(BaseModel):
    question: str


# -------------------------
# Load & Index Document
# -------------------------
# @app.post("/load")
# def load_document(req: LoadRequest):
#     global chunks, faiss_index, bm25, embeddings

#     try:
#         pages = extract_text(req.path)
#         if not pages:
#             raise ValueError("No text found in document")

#         chunks = chunk_pages(pages)
#         faiss_index, bm25, embeddings = build_indexes(chunks)

#         return {
#             "status": "document indexed",
#             "pages": len(pages),
#             "chunks": len(chunks)
#         }

#     except Exception as e:
#         raise HTTPException(status_code=500, detail=str(e))

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@app.post("/upload")
async def upload_document(file: UploadFile = File(...)): # Added async
    global chunks, faiss_index, bm25, embeddings

    try:
        file_path = os.path.join(UPLOAD_DIR, file.filename)

        # Use shutil to save the file properly without loading it all into RAM
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        # Process the text
        pages = extract_text(file_path)
        if not pages:
            raise ValueError("No text found in document")

        chunks = chunk_pages(pages)
        # This is where the heavy lifting happens
        faiss_index, bm25, embeddings = build_indexes(chunks)

        return {
            "status": "document uploaded & indexed",
            "filename": file.filename,
            "pages": len(pages),
            "chunks": len(chunks)
        }

    except Exception as e:
        print(f"Error during upload: {e}") # Debug print
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        file.file.close() # Always close the file stream

# -------------------------
# Ask Question
# -------------------------
@app.post("/ask")
def ask_question(req: AskRequest):
    if not chunks:
        raise HTTPException(
            status_code=400,
            detail="No document loaded. Call /load first."
        )

    results = hybrid_search(
        req.question,
        chunks,
        faiss_index,
        bm25,
        embeddings
    )

    answer = answer_from_context(req.question, results)

    return {
        "question": req.question,
        "answer": answer,
        "sources": [
            {"page": r["page"]} for r in results[:2]
        ]
    }
