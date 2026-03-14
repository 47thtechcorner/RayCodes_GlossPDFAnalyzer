# Gloss: Local RAG for Contracts

Gloss is a local-first Retrieval-Augmented Generation (RAG) system designed for private contract analysis. It uses Ollama to run lightweight embedding and LLM models entirely on your local machine.

## Tech Stack
- **Languages**: Python
- **LLM**: `qwen3.5:4b` (for generation)
- **Embeddings**: `nomic-embed-text` (via Ollama)
- **Libraries**: `pypdf`, `fpdf2`, `requests`, `numpy`

## Installation
1. Install Python dependencies:
   ```bash
   pip install pypdf fpdf2 requests numpy
   ```
2. Install Ollama and pull the required models:
   ```bash
   ollama pull qwen3.5:4b
   ollama pull nomic-embed-text
   ```

## Setup & Run
1. **Generate Sample Data**: Create 5 mock PDF contracts for testing.
   ```bash
   python generate_contracts.py
   ```
2. **Index Documents**: Extract text and generate vector embeddings.
   ```bash
   python index.py
   ```
3. **Query the RAG**: Ask questions about your contracts.
   ```bash
   python query.py "summarize liability clause"
   ```

## Features
- **Privacy First**: Fully offline processing. Your contracts never leave your hardware.
- **Instant Answers**: Local inference provides responses within seconds (hardware dependent).
- **Auditability**: Source citations for every answer provided by the system.

## Future Enhancements
- Support for complex tables and scanned OCR documents.
- Integration with local vector databases like ChromaDB for larger scale.
- Advanced hybrid search (Keyword + Semantic).
