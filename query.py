import json
import sys
import requests
import numpy as np

# Configuration
OLLAMA_EMBED_URL = "http://localhost:11434/api/embeddings"
OLLAMA_CHAT_URL = "http://localhost:11434/api/chat"
EMBEDDING_MODEL = "nomic-embed-text"
LLM_MODEL = "qwen3.5:4b"
INDEX_FILE = "index.json"

def get_embedding(text):
    """Gets the embedding for a piece of text from Ollama."""
    payload = {
        "model": EMBEDDING_MODEL,
        "prompt": text
    }
    response = requests.post(OLLAMA_EMBED_URL, json=payload)
    if response.status_code == 200:
        return response.json()["embedding"]
    else:
        raise Exception(f"Failed to get embedding: {response.text}")

def cosine_similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

def find_relevant_chunks(query_embedding, index, top_k=2):
    """Finds the most similar chunks from the index."""
    similarities = []
    for entry in index:
        sim = cosine_similarity(query_embedding, entry["embedding"])
        similarities.append((sim, entry))
    
    similarities.sort(key=lambda x: x[0], reverse=True)
    return [item[1] for item in similarities[:top_k]]

def query_rag(user_query):
    # Load index
    try:
        with open(INDEX_FILE, "r") as f:
            index = json.load(f)
    except FileNotFoundError:
        print(f"Error: Index file '{INDEX_FILE}' not found. Please run index.py first.")
        return

    # Embed query
    print(f"Embedding query: '{user_query}'...")
    query_embedding = get_embedding(user_query)

    # Retrieve context
    relevant_chunks = find_relevant_chunks(query_embedding, index)
    context = "\n\n".join([f"Source: {c['source']}\nContent: {c['chunk']}" for c in relevant_chunks])

    print(f"\n--- RETRIEVED CONTEXT ---")
    print(context)
    print(f"-------------------------\n")

    # Generate response
    print(f"Generating answer using {LLM_MODEL}...")
    prompt = f"""You are a professional legal assistant. Use the following context to summarize the liability clause.
If multiple contexts are provided, compare them briefly.

CONTEXT:
{context}

QUESTION: {user_query}
SUMMARY:"""

    payload = {
        "model": LLM_MODEL,
        "messages": [
            {"role": "user", "content": prompt}
        ],
        "stream": False,
        "think" : False
    }

    response = requests.post(OLLAMA_CHAT_URL, json=payload)
    if response.status_code == 200:
        result = response.json()
        answer = result.get("message", {}).get("content", "").strip()
        print("\n=== SYSTEM ANSWER ===")
        print(answer if answer else "Error: LLM returned empty response.")
        print("======================\n")
    else:
        print(f"Error: Failed to generate answer: {response.status_code} - {response.text}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python query.py \"your question here\"")
    else:
        query_text = sys.argv[1]
        query_rag(query_text)
