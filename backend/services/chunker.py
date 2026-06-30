def build_text_stream(pages):
    text_stream = ""
    page_map = []
    
    current_position = 0
    for page in pages:
        page_text = page["text"]
        start = current_position
        text_stream += page_text
        current_position += len(page_text)
        end = current_position
        
        page_map.append({
            "page": page["page"],
            "start": start,
            "end": end
        })
    return text_stream, page_map

def find_pages(chunk_start, chunk_end, page_map):
    pages = []
    
    for page in page_map:
        if chunk_start < page["end"] and chunk_end > page["start"]:
            pages.append(page["page"])
        
    return pages

def chunk_pages(pages, chunk_size = 500, overlap = 100):
    text_stream, page_map = build_text_stream(pages)
    
    chunks = []
    start = 0
    while start < len(text_stream):
        end = min(start+chunk_size, len(text_stream))
        
        chunk_text = text_stream[start:end]
        chunk_pages = find_pages(start, end, page_map)
        chunks.append({
            "pages": chunk_pages,
            "text": chunk_text
        })
        start += chunk_size-overlap
    return chunks