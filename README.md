# AI PDF QA Assistant

This is a Full-Stack AI chatbot built using python, FastAPI and React that reads PDFs uploaded by the user and answers questions asked by the user based on the information derived from them. 
The program first extracts text from the PDFs and splits them into overlapping chunks which are then converted into vectors known as embeddings using Sentence Transformers. 
Then when the user ask the chatbot a query, the question is itself embeded using the same model allowing FAISS (Facebook AI Similarity Search) to quickly find the relevant information since we have also embeded the chunks of information derived from the PDF. 
Finally, QWEN2.5 7B: the Large Language Model (LLM) which is locally hosted using Ollama responds intelligently based on the information retrieved by FAISS along with page-level source citations.

## Features:
- Upload and process multiple PDF documents
- Semantic search using Sentence Transformer embeddings
- Efficient retrieval of relevant document chunks using FAISS
- AI-powered question answering using a locally hosted Qwen2.5:7B model via Ollama
- Page-level source citations for every generated response
- Modern React-based conversational chat interface

## Pipeline:
### PDF Upload:
The user can upload multiple PDF documents. Uploaded PDFs are stored in the `uploads` directory, allowing them to persist between application restarts without needing to be uploaded again.

![Upload Function](images/image.png)

### Chunking:
When a PDF is uploaded, its text is extracted and split into multiple overlapping chunks. This is known as chunking. The chunks are appended to "metadata.json". This file not only stores the text of every chunk separately, but also stores useful information such as the pages they occupy (a given chunk can occupy multiple pages) and the document in which the chunk it found.

Here each chunk is of 500 characters with the first 100 characters overlapping with the perivous chunk.

### Embedding:
The newly constructed chunks are also converted to a "vector" or embeddings through a process known as embedding. Embeddings capture the semantic meaning of a peice of text. Two words that have similar letters don't have similar vector but two words that mean similar things have similar vectors. For example: if "dog" and "puppy" are embedded they will have similar vectors.

Embedding is handled by the pre-trained machine learning model all-MiniLM-L6-v2 found in the python Sentence Transformers library.
Embeddings of the uploaded chunks are appended to the "index.faiss" file.

### Chatting:
Once the PDF files have been uploaded the user can ask questions which are received by the locally Qwen2.5 7B LLM. To respond to the question the LLM needs relevant context from the uploaded documents. This is work is handled by the retreiver.

The retreiver embeds the user's question as well then using FAISS, quickly finds the nearest embeddings and thereby returns the most relevant chunks.In this implementation, the retreiver returns at most 5 chunks. However in order to filter out irrelevant chunks that are still technically the "5 most relevant", we use a threshold distance. If the distance of the vector of the chunk from that of the vector of the question is beyond the threshold, the retreiver rejects it. This prevents unrelated chunks from being passed to the language model simply because they are the closest available matches.

Once the LLM has received the most relevant chunks to use as context, it generates a response grounded in the retreived context, if it cannot find the answer to the user's question from the context, it replies, "I couldn't find that information in the uploaded documents."

Below every response, the application displays the document name and page numbers corresponding to the retrieved chunks used by the LLM. These source citations allow users to verify where the information originated.

![Chatting Function](images/image-1.png)


## Installation

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/AI-PDF-QA-Assistant.git

cd AI-PDF-QA-Assistant
```

### 2. Backend Setup

Navigate to the backend directory:

```bash
cd backend
```

Create and activate a virtual environment.

**Windows**

```bash
python -m venv venv

venv\Scripts\activate
```

**Linux/macOS**

```bash
python3 -m venv venv

source venv/bin/activate
```

Install the required Python packages:

```bash
pip install -r requirements.txt
```

### 3. Install Ollama

Download and install Ollama from:

https://ollama.com/download

Pull the language model used by this project:

```bash
ollama pull qwen2.5:7b
```
(You don't need to do this in any particular directory, anywhere is fine)

### 4. Start the Backend

From the `backend` directory, run:

```bash
python -m uvicorn app:app --reload
```

The backend will start at:

```
http://localhost:8000
```

### 5. Frontend Setup

Open a **new terminal**.

Navigate to the frontend directory:

```bash
cd frontend
```

Install the required Node packages:

```bash
npm install
```

Start the React development server:

```bash
npm run dev
```

The frontend will start at:

```
http://localhost:5173
```

### 6. Start Using the Application

Open your browser and navigate to:

```
http://localhost:5173
```

![UI](images/image=3.png)