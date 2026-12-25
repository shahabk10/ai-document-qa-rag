# Contributing

Thanks for your interest in AI Document Q&A (RAG).

## Development setup
```bash
git clone https://github.com/shahabk10/ai-document-qa-rag.git
cd ai-document-qa-rag
pip install -r requirements-dev.txt
pytest
```

## Guidelines
- Keep the retrieval core dependency-light and API-key free.
- Add or update tests in `tests/` for every behaviour change.
- Follow the existing code style (type hints, docstrings, small functions).
- Open an issue first for large changes (new retrievers, LLM providers).

## Pull requests
1. Fork, branch from `main`, make focused commits.
2. Ensure `pytest` passes.
3. Describe what changed and why in the PR template.
