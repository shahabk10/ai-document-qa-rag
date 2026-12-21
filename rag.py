"""AI Document Q&A — a small, dependency-light RAG pipeline.

Ask questions about your own documents and get answers grounded in the
document text, with the source chunks shown. No API key needed for the
retrieval core: chunking + TF-IDF retrieval + extractive answering.
An LLM can be plugged in later for fluent generation.
"""
from dataclasses import dataclass

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


@dataclass
class Chunk:
    text: str
    source: str
    index: int


def chunk_text(text: str, source: str, chunk_size: int = 500, overlap: int = 80) -> list[Chunk]:
    """Split a document into overlapping chunks so answers keep context."""
    words = text.split()
    if not words:
        return []
    step = max(1, chunk_size - overlap)
    chunks = []
    for i, start in enumerate(range(0, len(words), step)):
        piece = " ".join(words[start:start + chunk_size])
        if piece.strip():
            chunks.append(Chunk(text=piece, source=source, index=i))
        if start + chunk_size >= len(words):
            break
    return chunks


class DocumentQA:
    """Retrieval-augmented Q&A over a set of text documents."""

    def __init__(self, chunk_size: int = 500, overlap: int = 80):
        self.chunk_size = chunk_size
        self.overlap = overlap
        self.chunks: list[Chunk] = []
        self.vectorizer = TfidfVectorizer(stop_words="english")
        self.matrix = None

    def add_document(self, text: str, source: str = "document") -> int:
        new = chunk_text(text, source, self.chunk_size, self.overlap)
        self.chunks.extend(new)
        self._rebuild()
        return len(new)

    def _rebuild(self):
        if self.chunks:
            self.matrix = self.vectorizer.fit_transform([c.text for c in self.chunks])

    def retrieve(self, question: str, top_k: int = 3) -> list[tuple[Chunk, float]]:
        if self.matrix is None:
            return []
        query_vec = self.vectorizer.transform([question])
        scores = cosine_similarity(query_vec, self.matrix)[0]
        ranked = sorted(range(len(scores)), key=lambda i: scores[i], reverse=True)
        return [(self.chunks[i], float(scores[i])) for i in ranked[:top_k] if scores[i] > 0]

    def answer(self, question: str, top_k: int = 3) -> dict:
        """Return an extractive answer plus the sources it came from."""
        hits = self.retrieve(question, top_k)
        if not hits:
            return {"answer": "I could not find that in the documents.", "sources": []}
        best_chunk, best_score = hits[0]
        return {
            "answer": best_chunk.text,
            "confidence": round(best_score, 3),
            "sources": [
                {"source": c.source, "chunk": c.index, "score": round(s, 3)}
                for c, s in hits
            ],
        }
