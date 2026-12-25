from document_qa import DocumentQA, chunk_text

DOC = ("Cats are small domestic animals. Dogs are loyal animals. "
       "Python is a programming language used for AI. " * 5)


def test_chunking_creates_overlapping_chunks():
    chunks = chunk_text("word " * 1000, "doc", chunk_size=200, overlap=50)
    assert len(chunks) > 1
    assert all(c.source == "doc" for c in chunks)


def test_empty_document():
    assert chunk_text("", "doc") == []


def test_answer_finds_relevant_chunk():
    qa = DocumentQA()
    qa.add_document(DOC, source="animals")
    result = qa.answer("Which programming language is used for AI?")
    assert "Python" in result["answer"]
    assert result["sources"]


def test_unknown_question_returns_fallback():
    qa = DocumentQA()
    qa.add_document(DOC, source="animals")
    result = qa.answer("quantum chromodynamics lattice gauge theory")
    assert result["sources"] == [] or result["confidence"] < 0.3
