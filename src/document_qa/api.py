"""FastAPI service for AI Document Q&A.

Run: uvicorn document_qa.api:app --reload  (with PYTHONPATH=src)
or: uvicorn app:app --reload  (root shim)
Then POST /documents {"text": "...", "source": "notes"} and
POST /ask {"question": "..."}.
"""
from fastapi import FastAPI
from pydantic import BaseModel

from .rag import DocumentQA

app = FastAPI(title="AI Document Q&A (RAG)")
qa = DocumentQA()


class DocumentIn(BaseModel):
    text: str
    source: str = "document"


class QuestionIn(BaseModel):
    question: str
    top_k: int = 3


@app.post("/documents")
def add_document(doc: DocumentIn):
    added = qa.add_document(doc.text, doc.source)
    return {"chunks_added": added, "total_chunks": len(qa.chunks)}


@app.post("/ask")
def ask(q: QuestionIn):
    return qa.answer(q.question, q.top_k)


@app.get("/health")
def health():
    return {"status": "ok", "chunks": len(qa.chunks)}
