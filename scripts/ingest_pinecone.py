"""
One-time (or repeatable) ingestion script.

Usage:
    python scripts/ingest_pinecone.py

Run this BEFORE starting the chatbot for the first time, or whenever the
source PDF changes.  The script loads the PDF, splits it into chunks, creates
the Pinecone index if it does not exist, and upserts all chunks with metadata.
"""
import sys
import os

# Make sure the project root is on sys.path when running this script directly.
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from tech.config import PDF_PATH, PINECONE_INDEX_NAME, PINECONE_NAMESPACE
from tech.pdf_load import PdfLoader
from tech.text_split import TextSplit
from tech.create_vector import Vectors


def main() -> None:
    print(f"[ingest] PDF path   : {PDF_PATH}")
    print(f"[ingest] Index name : {PINECONE_INDEX_NAME}")
    print(f"[ingest] Namespace  : {PINECONE_NAMESPACE}")
    print()

    print("[ingest] Loading PDF …")
    docs = PdfLoader(PDF_PATH).pdf_loads()
    print(f"[ingest]   {len(docs)} page(s) loaded")

    print("[ingest] Splitting into chunks …")
    chunks = TextSplit(docs).text_splitter()
    print(f"[ingest]   {len(chunks)} chunk(s) created")

    print("[ingest] Upserting to Pinecone …")
    Vectors(chunks).embed()
    print(f"[ingest]   Done. {len(chunks)} chunk(s) upserted.")
    print()
    print("[ingest] Ingestion complete. You can now start the chatbot.")


if __name__ == "__main__":
    main()
