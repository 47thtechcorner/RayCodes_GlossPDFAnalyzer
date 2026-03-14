import os
import json
import requests
from pypdf import PdfReader

# Configuration
OLLAMA_URL = "http://localhost:11434/api/embeddings"
EMBEDDING_MODEL = "nomic-embed-text"
CONTRACTS_DIR = "contracts"
INDEX_FILE = "index.json"

def extract_text_from_pdf(pdf_path):
    """Extracts text from a PDF file."""
    reader = PdfReader(pdf_path)
    text = ""
    for page in reader.pages:
        text += page.extract_text()
    return text

def chunk_text(text, chunk_size=500, overlap=50):
    """Splits text into smaller chunks for indexing."""
    chunks = []
    words = text.split()
    for i in range(0, len(words), chunk_size - overlap):
        chunk = " ".join(words[i:i + chunk_size])
        chunks.append(chunk)
    return chunks

def get_embedding(text):
    """Gets the embedding for a piece of text from Ollama."""
    payload = {
        "model": EMBEDDING_MODEL,
        "prompt": text
    }
    response = requests.post(OLLAMA_URL, json=payload)
    if response.status_code == 200:
        return response.json()["embedding"]
    else:
        raise Exception(f"Failed to get embedding: {response.text}")

def index_contracts():
    """Indexes all contracts in the directory."""
    index = []
    
    if not os.path.exists(CONTRACTS_DIR):
        print(f"Error: Directory '{CONTRACTS_DIR}' not found.")
        return

    for filename in os.listdir(CONTRACTS_DIR):
        if filename.endswith(".pdf"):
            pdf_path = os.path.join(CONTRACTS_DIR, filename)
            print(f"Indexing: {filename}")
            
            text = extract_text_from_pdf(pdf_path)
            chunks = chunk_text(text)
            
            for i, chunk in enumerate(chunks):
                print(f"  Processing chunk {i+1}/{len(chunks)}...")
                embedding = get_embedding(chunk)
                index.append({
                    "source": filename,
                    "chunk": chunk,
                    "embedding": embedding
                })

    with open(INDEX_FILE, "w") as f:
        json.dump(index, f)
    
    print(f"Indexing complete. Saved to {INDEX_FILE}")

if __name__ == "__main__":
    index_contracts()
