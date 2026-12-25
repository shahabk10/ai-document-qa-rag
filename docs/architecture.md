# Architecture

```text
Documents ──► Chunking ──► TF-IDF index ──► Cosine retrieval ──► Extractive answer + sources
              (overlap)     (scikit-learn)    (top-k chunks)       (or honest fallback)
```

| Stage | Module | Notes |
|---|---|---|
| Chunking | `src/document_qa/rag.py: chunk_text` | Overlapping word windows keep context |
| Indexing | `DocumentQA._rebuild` | TF-IDF over all chunks, English stop-words |
| Retrieval | `DocumentQA.retrieve` | Cosine similarity, positive scores only |
| Answering | `DocumentQA.answer` | Best chunk + source list + confidence |
| API | `src/document_qa/api.py` | FastAPI: `/documents`, `/ask`, `/health` |

Design choices:
- **No API key / no GPU** for the core, so it runs anywhere and is easy to audit.
- **Grounded answers**: every answer returns its source chunks; no match means
  an explicit fallback instead of a fabricated answer.
- **Pluggable**: swap TF-IDF for embeddings + a vector DB, or add an LLM
  generation layer on top of `retrieve()` without changing the API.
