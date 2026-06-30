from fastapi import APIRouter, UploadFile, File
import os

from services.pdf_loader import extract_pages
from services.chunker import chunk_pages
from services.embedder import create_embeddings

from services.vector_store import append_metadata
from services.vector_store import append_embeddings
from services.vector_store import index_size

router = APIRouter()

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


@router.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):

    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as f:
        f.write(await file.read())

    pages = extract_pages(file_path)
    chunks = chunk_pages(pages)
    embeddings = create_embeddings(chunks)
    
    append_metadata(chunks, file.filename)
    append_embeddings(embeddings)
    return {
        "num_chunks": len(chunks),
        "message": "Document added successfully",
        "vectors_in_index": index_size()
    }