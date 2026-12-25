"""AI Document Q&A — retrieval-augmented generation over your documents."""

from .rag import Chunk, DocumentQA, chunk_text

__all__ = ["Chunk", "DocumentQA", "chunk_text"]
__version__ = "1.0.0"
