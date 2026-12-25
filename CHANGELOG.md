# Changelog

All notable changes to this project are documented here.
Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [1.0.0] - 2026-12-25
### Changed
- Professional repository restructure: core code moved to `src/document_qa/`
  (`rag.py`, `api.py`), examples in `examples/`, docs in `docs/`,
  architecture diagram in `assets/`, CI workflow, issue/PR templates.
- Root `app.py`, `demo.py` and `rag.py` kept as backward-compatible shims,
  so existing commands keep working unchanged.

### Added
- API tests (`tests/test_api.py`), `pyproject.toml`, `LICENSE`,
  `CONTRIBUTING.md`, `.gitignore`, `requirements-dev.txt`.

## [0.1.0] - 2026-12-21
### Added
- Initial release: chunking + TF-IDF retrieval + extractive answering,
  FastAPI service (`/documents`, `/ask`, `/health`), CLI demo, 4 unit tests.
