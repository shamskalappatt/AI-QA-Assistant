import fitz

def extract_pages(pdf_path: str) -> str: 
    document = fitz.open(pdf_path)
    pages = []
    for page_num,page in enumerate(document):
        text = page.get_text() 
        pages.append({
            "page": page_num + 1,
            "text": text
        })
    document.close()
    return pages