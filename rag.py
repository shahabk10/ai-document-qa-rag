"""Backward-compatible shim. Canonical module: src/document_qa/rag.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))
from document_qa.rag import Chunk, DocumentQA, chunk_text  # noqa: E402,F401
