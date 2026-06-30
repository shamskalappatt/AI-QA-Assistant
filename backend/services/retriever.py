from services.vector_store import load_index
from services.vector_store import load_metadata
from services.embedder import embed_query

THRESHOLD = 1.4

def search_index(question_embedding, k=5):
    index = load_index()
    distances, indices = index.search(question_embedding,k)
    return distances[0],indices[0]

def retrieve(question, k=5):
    embedding = embed_query(question)
    distances, indices = search_index(embedding,k)
    metadata = load_metadata()
    
    results = []
    for distance, idx in zip(distances, indices):
        if distance < THRESHOLD:
            results.append(metadata[idx])
    return results
