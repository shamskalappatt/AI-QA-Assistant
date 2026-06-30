from ollama import chat

def generate_answer(question, context):
    
    context_text = ""
    for i, chunk in enumerate(context, start=1):
        context_text += f"""
Context {i}

Document: {chunk["document"]}
Pages: {chunk["pages"]}

{chunk["text"]}

-------------------------------
"""

    prompt = f"""
You are a helpful AI assistant.

Answer ONLY using the provided context.

If the answer is not present in the context, reply exactly:
"I couldn't find that information in the uploaded documents."

Context:
{context_text}

Question:
{question}

Answer:
"""
    response = chat(
        model="qwen2.5:7b",
        messages=[{
            "role": "user",
            "content": prompt
        }]
    )
    return response["message"]["content"]