"""
PII Redaction + Pinecone Ingestion Experiment
============================================
Pipeline:
  1. Load  → farmers_pii_sample.pdf  (PyPDFLoader)
  2. Split → RecursiveCharacterTextSplitter
  3. Redact → Microsoft Presidio (NER + pattern matching)
  4. Embed  → HuggingFace all-MiniLM-L6-v2
  5. Upsert → Pinecone  (index: customer-support-chatbot, namespace: farmer_test_PII)

Usage:
    python experiment/test.py
"""
import sys
import os

# Allow imports from project root
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from pathlib import Path

# ── Presidio ─────────────────────────────────────────────────────────────────
from presidio_analyzer import AnalyzerEngine
from presidio_anonymizer import AnonymizerEngine

# ── LangChain / project helpers ───────────────────────────────────────────────
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_pinecone import PineconeVectorStore

from tech.embeddings import get_embeddings
from tech.pinecone_store import get_pinecone_client, ensure_index_exists
from tech.config import (
    PINECONE_INDEX_NAME,
    PINECONE_DIMENSION,
    PINECONE_METRIC,
    PINECONE_CLOUD,
    PINECONE_REGION,
)

# ── Config ────────────────────────────────────────────────────────────────────
PDF_PATH      = Path(__file__).parent / "data" / "farmers_pii_sample.pdf"
NAMESPACE     = "farmer_test_PII"          # separate namespace from production
CHUNK_SIZE    = 300
CHUNK_OVERLAP = 50


# ── Step 1: Presidio setup ────────────────────────────────────────────────────
print("\n[1/5] Setting up Presidio PII engine ...")
analyzer  = AnalyzerEngine()          # uses en_core_web_lg via spacy
anonymizer = AnonymizerEngine()

# PII entity types Presidio will detect and redact
PII_ENTITIES = [
    "PERSON",
    "PHONE_NUMBER",
    "EMAIL_ADDRESS",
    "LOCATION",
    "IN_AADHAAR",        # Indian Aadhaar number (12 digits)
    "IN_PAN",            # Indian PAN card
    "CREDIT_CARD",
    "IBAN_CODE",
    "US_BANK_NUMBER",    # catches generic account numbers too
    "DATE_TIME",
]


def redact_pii(text: str) -> str:
    """Detect and mask PII in a text string using Presidio."""
    results = analyzer.analyze(
        text=text,
        language="en",
        entities=PII_ENTITIES,
    )
    if not results:
        return text
    anonymized = anonymizer.anonymize(text=text, analyzer_results=results)
    return anonymized.text


# ── Step 2: Load PDF ──────────────────────────────────────────────────────────
print(f"[2/5] Loading PDF: {PDF_PATH}")
loader = PyPDFLoader(str(PDF_PATH))
docs   = loader.load()
print(f"      {len(docs)} page(s) loaded")

# ── Step 3: Split into chunks ─────────────────────────────────────────────────
print("[3/5] Splitting into chunks ...")
splitter = RecursiveCharacterTextSplitter(
    chunk_size=CHUNK_SIZE,
    chunk_overlap=CHUNK_OVERLAP,
)
chunks = splitter.split_documents(docs)
print(f"      {len(chunks)} chunk(s) created")

# ── Step 4: Redact PII from every chunk ───────────────────────────────────────
print("[4/5] Redacting PII with Presidio ...")

redacted_count = 0
for i, chunk in enumerate(chunks):
    original  = chunk.page_content
    redacted  = redact_pii(original)
    chunk.page_content = redacted

    if original != redacted:
        redacted_count += 1
        print(f"\n  -- Chunk {i+1} (PII found) --")
        print(f"  BEFORE: {original[:200]}")
        print(f"  AFTER : {redacted[:200]}")

print(f"\n      {redacted_count}/{len(chunks)} chunks had PII redacted")

# ── Step 5: Embed + Upsert to Pinecone ───────────────────────────────────────
print(f"[5/5] Upserting redacted chunks to Pinecone namespace='{NAMESPACE}' ...")

# Reuse existing index (customer-support-chatbot) but in a different namespace
# so it stays completely separate from production data.
ensure_index_exists()   # creates index if missing (no-op if already present)

embeddings = get_embeddings()

vectorstore = PineconeVectorStore.from_documents(
    documents=chunks,
    embedding=embeddings,
    index_name=PINECONE_INDEX_NAME,
    namespace=NAMESPACE,
)

print(f"\n✅ Done! {len(chunks)} redacted chunks stored in Pinecone.")
print(f"   Index     : {PINECONE_INDEX_NAME}")
print(f"   Namespace : {NAMESPACE}")
print()
print("To query these chunks:")
print("  from langchain_pinecone import PineconeVectorStore")
print("  from tech.embeddings import get_embeddings")
print(f"  vs = PineconeVectorStore(index_name='{PINECONE_INDEX_NAME}',")
print(f"       embedding=get_embeddings(), namespace='{NAMESPACE}', text_key='text')")
print("  results = vs.similarity_search('Ramesh Kumar', k=3)")
