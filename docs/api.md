# API Reference

Base URL (local): `http://localhost:8000` · Interactive docs: `/docs`

## POST /documents
Add a document to the index.
```bash
curl -X POST localhost:8000/documents -H 'Content-Type: application/json' \
  -d '{"text": "Your document text...", "source": "notes"}'
# {"chunks_added": 1, "total_chunks": 1}
```

## POST /ask
Ask a question; returns the best-matching chunk with sources and confidence.
```bash
curl -X POST localhost:8000/ask -H 'Content-Type: application/json' \
  -d '{"question": "What does the document say about pricing?", "top_k": 3}'
```

## GET /health
```bash
curl localhost:8000/health
# {"status": "ok", "chunks": 1}
```
