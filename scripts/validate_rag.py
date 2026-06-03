"""
Smoke-test script to validate that the full RAG pipeline works end-to-end.

Usage:
    python scripts/validate_rag.py
    python scripts/validate_rag.py "Your custom question here"

Prerequisites: run ingest_pinecone.py first and ensure .env is populated.
"""
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def main() -> None:
    question = (
        sys.argv[1]
        if len(sys.argv) > 1
        else "What should a farmer do if an order is delayed?"
    )

    print(f"[validate] Question: {question}")
    print("[validate] Loading chain (first call may take a moment) …")

    from workflow.flow import WorkFlow

    workflow = WorkFlow(question)
    answer = workflow.flow()

    print(f"[validate] Answer  : {answer}")
    print()
    print("[validate] Pipeline is working correctly.")


if __name__ == "__main__":
    main()
