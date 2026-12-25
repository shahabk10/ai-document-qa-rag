# AI Document Q&A (RAG Chatbot)

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-API-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-TF--IDF-F7931E?logo=scikitlearn&logoColor=white)](https://scikit-learn.org/)
[![Tests](https://img.shields.io/badge/tests-pytest-0A9EDC?logo=pytest&logoColor=white)](tests/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Ask questions about your own documents and get answers **grounded in the
document text — with sources shown**, so you can verify every answer.

A small, clean implementation of **Retrieval-Augmented Generation (RAG)**:
documents are split into chunks, indexed, and the most relevant chunks are
retrieved to answer each question. The retrieval core needs **no API key and
no GPU**, which makes it easy to run, test and extend — plug in an LLM for
fluent generation, or swap TF-IDF for embeddings + a vector database.

![RAG pipeline](assets/architecture.svg)

## Features
- 📄 Overlapping document chunking that preserves context
- 🔎 TF-IDF indexing + cosine-similarity retrieval (scikit-learn)
- ✅ Extractive answers with **source chunks and a confidence score**
- 🚫 Honest fallback — if nothing matches, it says so instead of inventing
- ⚡ FastAPI service with `/documents`, `/ask` and `/health` endpoints
- 🧪 Unit + API tests, CI on every push

## How it works
1. **Chunking** — documents are split into overlapping chunks.
2. **Indexing** — chunks are vectorized with TF-IDF.
3. **Retrieval** — a question is matched against chunks by cosine similarity.
4. **Answering** — the best chunk is returned with its source and confidence.

Details: [docs/architecture.md](docs/architecture.md)

## Tech stack
Python · scikit-learn · FastAPI · Pydantic · pytest

## Installation
```bash
git clone https://github.com/shahabk10/ai-document-qa-rag.git
cd ai-document-qa-rag
pip install -r requirements.txt
```

## Usage
```bash
python demo.py                    # command-line demo
uvicorn app:app --reload          # API server at localhost:8000
pytest                            # run tests (pip install -r requirements-dev.txt)
```

As a library:
```python
from document_qa import DocumentQA   # with PYTHONPATH=src, or pip install .

qa = DocumentQA()
qa.add_document("Your document text...", source="notes")
print(qa.answer("What does the document say?"))
```

More: [docs/usage.md](docs/usage.md) · [docs/api.md](docs/api.md)

## API
```bash
curl -X POST localhost:8000/documents -H 'Content-Type: application/json' \
  -d '{"text": "Your document text...", "source": "notes"}'
curl -X POST localhost:8000/ask -H 'Content-Type: application/json' \
  -d '{"question": "What does the document say about pricing?"}'
```

## Results
The demo correctly answers pricing/delivery questions from the sample
document and returns the honest fallback for out-of-scope questions
(e.g. "What is the capital of France?"). Test suite covers chunking,
empty documents, relevant-answer retrieval, unknown-question fallback
and the HTTP API.

## Project structure
```text
.
├── src/document_qa/     # core package: rag.py (pipeline), api.py (FastAPI)
├── tests/               # unit + API tests
├── examples/            # CLI demo + sample document
├── docs/                # architecture, API reference, usage guide
├── assets/              # diagrams
├── .github/             # CI workflow, issue/PR templates
├── app.py / demo.py / rag.py   # backward-compatible entry points
├── pyproject.toml · requirements.txt · LICENSE · CHANGELOG.md
└── README.md
```

## Roadmap
- Embedding-based retrieval (sentence-transformers + FAISS)
- LLM answer generation with citations
- PDF / Word document loaders
- WhatsApp and website chat widgets

## Contributing
See [CONTRIBUTING.md](CONTRIBUTING.md). Changes are tracked in
[CHANGELOG.md](CHANGELOG.md).

## License
[MIT](LICENSE) © 2026 Shahab Ullah Khattak

## Author
**Shahab Ullah Khattak** — AI Engineer, Islamabad, Pakistan.
Founder of Nexora AI, building AI chatbots and automation for businesses.
GitHub: [@shahabk10](https://github.com/shahabk10)
