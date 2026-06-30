import faiss
import numpy as np
import json
import os

from fastapi import HTTPException

METADATA_PATH = "vector_store/metadata.json"
INDEX_PATH = "vector_store/index.faiss"

def load_metadata():
    if not os.path.exists(METADATA_PATH):
        return []
    with open(METADATA_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

def save_metadata(metadata):
    with open(METADATA_PATH, "w", encoding="utf-8") as f:
        json.dump(metadata, f, indent=4, ensure_ascii=False)
        
def append_metadata(chunks, document_name):
    metadata = load_metadata()
    
    if any(chunk["document"] == document_name for chunk in metadata):
        raise HTTPException(
            status_code=400,
            detail = f"{document_name} aleady exists."
        )
    
    next_id = len(metadata)
    for chunk in chunks:
        chunk["id"] = next_id
        chunk["document"] = document_name
        
        metadata.append(chunk)
        next_id += 1
    save_metadata(metadata)

def load_index():
    return faiss.read_index(INDEX_PATH)

def append_embeddings(embeddings):
    embeddings = np.asarray(embeddings, dtype=np.float32)
    if os.path.exists(INDEX_PATH):
        index = faiss.read_index(INDEX_PATH)
    else:
        dimension = embeddings.shape[1]
        index = faiss.IndexFlatL2(dimension)
    index.add(embeddings)
    faiss.write_index(index, INDEX_PATH)
    
def index_size():
    index = load_index()
    return index.ntotal