from fastapi import APIRouter
from pydantic import BaseModel

from services.retriever import retrieve
from services.llm import generate_answer

router = APIRouter()

class ChatRequest(BaseModel):
    question: str
    
@router.post("/chat")
def chat(request: ChatRequest):
    context = retrieve(request.question)
    
    if not context:
        return {
            "answer": "I couldn't find that information in the uploaded documents.",
            "sources": []
        }
        
    answer = generate_answer(request.question, context)
    
    sources = []
    if answer.strip() != "I couldn't find that information in the uploaded documents.":
        for chunk in context:
            sources.append({
                "document": chunk["document"],
                "pages": chunk["pages"],
            })        
    
    merged_sources = []
    for source in sources:
        if not merged_sources:
            merged_sources.append(source)
            continue
        
        last = merged_sources[-1]
        if last["document"] == source["document"]:
            last_pages = set(last["pages"])
            current_pages = set(source["pages"])
            
            overlap = len(last_pages & current_pages) > 0
            consecutive = (max(last_pages)+1 == min(current_pages) or
                           max(current_pages)+1 == min(last_pages))
            
            if overlap or consecutive:
                last["pages"] = sorted(last_pages | current_pages)
                continue
        
        merged_sources.append(source)
    
    return {
        "answer": answer,
        "sources": merged_sources
    }