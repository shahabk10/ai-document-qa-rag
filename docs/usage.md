# Usage

## As a library
```python
from document_qa import DocumentQA   # PYTHONPATH=src, or pip install .

qa = DocumentQA()
qa.add_document("Nexora AI builds AI chatbots. Packages start at 79 dollars.",
                source="overview")
print(qa.answer("How much does a chatbot cost?"))
# {'answer': '...', 'confidence': 0.42,
#  'sources': [{'source': 'overview', 'chunk': 0, 'score': 0.42}]}
```

## Tuning
- `chunk_size` (default 500 words) and `overlap` (default 80) control chunking.
- `top_k` controls how many source chunks are returned per answer.
- Lower `confidence` means a weaker match — treat answers below ~0.1 with care.
