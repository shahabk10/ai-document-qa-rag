# AI Document Q&A (RAG Chatbot)

Ask questions about your own documents and get answers grounded in the
document text — with sources shown, so you can verify every answer.

This is a small, clean implementation of **Retrieval-Augmented Generation
(RAG)**: documents are split into chunks, indexed, and the most relevant
chunks are retrieved to answer each question. The retrieval core needs
**no API key and no GPU**, which makes it easy to run, test and extend
(for example by plugging in an LLM for fluent answer generation, or
swapping TF-IDF for embeddings + a vector database).

## How it works
1. **Chunking** — documents are split into overlapping chunks so answers keep their context.
2. **Indexing** — chunks are vectorized with TF-IDF.
3. **Retrieval** — a question is matched against chunks by cosine similarity.
4. **Answering** — the best-matching chunk is returned with its source and a confidence score. If nothing matches, the system says so instead of making something up.

## Tech stack
Python · scikit-learn · FastAPI · pytest

## Quick start
```bash
pip install -r requirements.txt
python demo.py            # command-line demo
uvicorn app:app --reload  # API server
pytest                    # run tests
```

## API
```bash
curl -X POST localhost:8000/documents -H 'Content-Type: application/json' \
  -d '{"text": "Your document text...", "source": "notes"}'
curl -X POST localhost:8000/ask -H 'Content-Type: application/json' \
  -d '{"question": "What does the document say about pricing?"}'
```

## Roadmap
- Embedding-based retrieval (sentence-transformers + FAISS)
- LLM answer generation with citations
- PDF / Word document loaders
- WhatsApp and website chat widgets

## Author
Shahab Ullah Khattak — AI Engineer, Islamabad, Pakistan.
Founder of Nexora AI, building AI chatbots and automation for businesses.
