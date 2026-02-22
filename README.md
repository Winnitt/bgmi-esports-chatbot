# BGMI Esports AI Assistant (RAG-Based System)

## Overview

This project is a domain-specific AI chatbot built using a Retrieval-Augmented Generation (RAG) architecture.

The system crawls BGMI Esports tournament data, processes it into semantic chunks, stores embeddings in a vector database, and answers complex user queries using a local LLM.

The chatbot supports structured tournament queries such as:
- Tournament winners
- Prize pool comparisons
- Leaderboard rankings
- Multi-field extraction
- Cross-tournament reasoning

---

## Architecture Flow

User Query
    ↓
Query Embedding
    ↓
FAISS Vector Search
    ↓
Top-K Relevant Context
    ↓
LLM Prompt Construction
    ↓
Generated Answer
    ↓
Streamlit Chat Interface

---

## Tech Stack

- Python
- Streamlit
- FAISS (Vector Search)
- Ollama (Local LLM)
- Selenium (Web Crawling)
- NumPy

---

## How To Run

1. Install dependencies:
   pip install -r requirements.txt

2. Generate chunks:
   python prepare_chunks.py

3. Start application:
   streamlit run app.py

---

## Notes

- Generated files such as chunks.pkl are excluded from the repository.
- The system runs entirely locally.
- Designed for domain-restricted question answering.