"""Backward-compatible entry point. Canonical app: src/document_qa/api.py

Run: uvicorn app:app --reload
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))
from document_qa.api import app  # noqa: E402,F401
