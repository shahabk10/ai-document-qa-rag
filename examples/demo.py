"""Command-line demo. Run from repo root: PYTHONPATH=src python examples/demo.py"""
from document_qa import DocumentQA

DOC = """
Nexora AI builds AI chatbots for businesses. The chatbot answers customer
questions on websites and WhatsApp, 24 hours a day. Packages start at
79 dollars for a basic chatbot and 199 dollars for an advanced chatbot
with booking and lead capture. Every project starts with a free demo.
Delivery usually takes three to seven days depending on the features.
"""

if __name__ == "__main__":
    qa = DocumentQA()
    qa.add_document(DOC, source="nexora-overview")
    for question in ["How much does a chatbot cost?",
                     "How long does delivery take?",
                     "What is the capital of France?"]:
        result = qa.answer(question)
        print(f"\nQ: {question}\nA: {result['answer'][:200]}")
        print("Sources:", result["sources"])
