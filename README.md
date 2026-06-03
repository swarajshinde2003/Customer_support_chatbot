# 🤖 Customer Support Chatbot

A Retrieval-Augmented Generation (RAG) chatbot for farmer support, built with
**FastAPI + Streamlit + LangChain + Pinecone + LangSmith**.

---

## Architecture

```
┌──────────────────────────────────────────────────────────────────────────┐
│                         User (Browser)                                   │
│                        app.py  UI                                        │
│   ┌──────────────────────────────────────────────────────────────────┐   │
│   │  Sidebar: backend health · Clear Chat button                     │   │
│   │  Chat area: st.chat_message bubbles (user + assistant)           │   │
│   │  Input: st.chat_input → POST /ask  (JSON)                        │   │
│   └──────────────────────────────────────────────────────────────────┘   │
└──────────────────────────┬───────────────────────────────────────────────┘
                           │ HTTP POST /ask  { "question": "…" }
                           ▼
┌──────────────────────────────────────────────────────────────────────────┐
│                    FastAPI backend  (main.py)                            │
│  • CORSMiddleware                                                        │
│  • Python logging: request start / latency / errors                     │
│  • POST /ask  →  WorkFlow(question).flow()                              │
│  • GET  /     →  health check                                           │
└──────────────────────────┬───────────────────────────────────────────────┘
                           │
                           ▼
┌──────────────────────────────────────────────────────────────────────────┐
│                   WorkFlow  (workflow/flow.py)                           │
│  • _build_chain()  cached once per process lifetime (lru_cache)         │
│      ┌─────────────────────────────────────────────────────────┐        │
│      │ 1. Embeds().load_vec()  →  PineconeVectorStore          │        │
│      │ 2. llm()               →  ChatOpenAI (Ollama endpoint)  │        │
│      │ 3. Retriever(vs, llm).chain()  →  ConversationalChain   │        │
│      └─────────────────────────────────────────────────────────┘        │
│  • query(chain, question).response()  →  answer string                  │
└──────────────────────────┬───────────────────────────────────────────────┘
                           │
          ┌────────────────┴─────────────────┐
          ▼                                   ▼
┌─────────────────────┐             ┌──────────────────────┐
│  Pinecone  (cloud)  │             │  Ollama LLM endpoint │
│  Index: customer-   │             │  model: gpt-oss:120b  │
│  support-chatbot    │             │  via OpenAI-compat   │
│  Namespace: farmer- │             │  ChatOpenAI client   │
│  support-v1         │             └──────────────────────┘
│  Embeddings:        │
│  all-MiniLM-L6-v2  │
│  (384 dimensions)   │
└─────────────────────┘
          ▲
          │ (one-time ingestion, not at chat time)
┌─────────────────────────────────────────────────────────────────────────┐
│              scripts/ingest_pinecone.py   (run manually)                │
│                                                                         │
│   PdfLoader(PDF_PATH).pdf_loads()                                       │
│       ↓                                                                 │
│   TextSplit(docs).text_splitter()   chunk_size=200, overlap=50          │
│       ↓                                                                 │
│   Vectors(chunks).embed()                                               │
│       → ensure Pinecone index exists (ServerlessSpec)                   │
│       → PineconeVectorStore.from_documents(...)  upsert all chunks      │
└─────────────────────────────────────────────────────────────────────────┘

Observability
─────────────
  Every LangChain chain invocation is automatically traced to LangSmith.
  Each trace carries: run_name, tags, and metadata (project, vector_store).
  FastAPI logs request start, answer latency, and errors via Python logging.
```

---

## Folder Structure

```
Customer_support_chatbot/
├── main.py                    # FastAPI entry point
├── app.py                     # Streamlit chat UI
├── requirements.txt           # Python dependencies
├── .env                       # Secrets & config  (never commit)
├── .env.example               # Safe template to share
├── .gitignore
│
├── data/
│   └── Farmer_Support_QA.pdf  # Source knowledge base
│
├── tech/
│   ├── __init__.py
│   ├── config.py              # Central settings (loads .env)
│   ├── embeddings.py          # Shared HuggingFace embedding factory
│   ├── pinecone_store.py      # Pinecone client / index / vectorstore helpers
│   ├── create_vector.py       # Upsert documents into Pinecone
│   ├── load_vector.py         # Load existing Pinecone vector store
│   ├── model_loader.py        # ChatOpenAI (Ollama-compatible) LLM factory
│   ├── retriever.py           # ConversationalRetrievalChain builder
│   ├── query.py               # Query wrapper with LangSmith run config
│   ├── pdf_load.py            # PyPDFLoader wrapper
│   └── text_split.py          # RecursiveCharacterTextSplitter wrapper
│
├── workflow/
│   ├── __init__.py
│   └── flow.py                # Orchestrates load → retrieve → answer
│
├── scripts/
│   ├── ingest_pinecone.py     # One-time document ingestion
│   └── validate_rag.py        # End-to-end smoke test
│
├── notebook/
│   ├── api_tester.ipynb
│   └── experiments.ipynb
│
└── vectors/                   # Legacy FAISS files (no longer used)
```

---

## Environment Variables

Copy `.env.example` to `.env` and fill in your secrets.

| Variable | Default | Description |
|---|---|---|
| `OLLAMA_API_KEY` | — | API key for the Ollama/OpenAI-compatible LLM endpoint |
| `LLM_BASE_URL` | `https://ollama.com/v1` | LLM base URL |
| `LLM_MODEL` | `gpt-oss:120b` | Model name |
| `LLM_TEMPERATURE` | `0.2` | LLM temperature |
| `PDF_PATH` | `data/Farmer_Support_QA.pdf` | Path to the knowledge-base PDF |
| `EMBEDDING_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | HuggingFace embedding model |
| `PINECONE_API_KEY` | — | **Required** – Pinecone API key |
| `PINECONE_INDEX_NAME` | `customer-support-chatbot` | Pinecone index name |
| `PINECONE_CLOUD` | `aws` | Cloud provider for serverless index |
| `PINECONE_REGION` | `us-east-1` | Cloud region |
| `PINECONE_NAMESPACE` | `farmer-support-v1` | Pinecone namespace |
| `PINECONE_METRIC` | `cosine` | Distance metric |
| `PINECONE_DIMENSION` | `384` | Must match embedding model output dimension |
| `RETRIEVER_K` | `3` | Number of chunks retrieved per query |
| `LANGCHAIN_TRACING_V2` | `true` | Enable LangSmith tracing |
| `LANGCHAIN_API_KEY` | — | **Required** – LangSmith API key |
| `LANGCHAIN_PROJECT` | `customer-support-chatbot` | LangSmith project name |
| `LANGCHAIN_ENDPOINT` | `https://api.smith.langchain.com` | LangSmith endpoint |
| `API_URL` | `http://127.0.0.1:8000/ask` | FastAPI URL used by Streamlit |

---

## Step-by-Step Setup

### 1 – Clone and create virtual environment

```bash
git clone <repo-url>
cd Customer_support_chatbot

python -m venv customer_env
# Windows
customer_env\Scripts\activate
# macOS/Linux
source customer_env/bin/activate
```

### 2 – Install dependencies

```bash
pip install -r requirements.txt
```

### 3 – Configure environment

```bash
cp .env.example .env
```

Edit `.env` and fill in:
- `OLLAMA_API_KEY`
- `PINECONE_API_KEY`
- `LANGCHAIN_API_KEY`

---

## Pinecone Setup

### Sign up and get an API key

1. Go to [https://www.pinecone.io/](https://www.pinecone.io/) and create a free account.
2. In the Pinecone console, create an API key under **API Keys**.
3. Paste it into `PINECONE_API_KEY` in your `.env`.

> **Important:** The first time `ingest_pinecone.py` runs it will automatically
> create a serverless index named `customer-support-chatbot` in `aws / us-east-1`
> with dimension `384` and metric `cosine`.  
> If you change `EMBEDDING_MODEL` you **must** update `PINECONE_DIMENSION` to
> match and delete/recreate the index.

### Ingest the PDF (run once before chatting)

```bash
python scripts/ingest_pinecone.py
```

Expected output:

```
[ingest] PDF path   : data/Farmer_Support_QA.pdf
[ingest] Index name : customer-support-chatbot
[ingest] Namespace  : farmer-support-v1

[ingest] Loading PDF …
[ingest]   12 page(s) loaded
[ingest] Splitting into chunks …
[ingest]   87 chunk(s) created
[ingest] Upserting to Pinecone …
[ingest]   Done. 87 chunk(s) upserted.

[ingest] Ingestion complete. You can now start the chatbot.
```

---

## Running the Application

### Start the FastAPI backend

```bash
python -m uvicorn main:app --reload
```

The API will be available at `http://127.0.0.1:8000`.

Test it:

```bash
curl -X POST http://127.0.0.1:8000/ask \
  -H "Content-Type: application/json" \
  -d '{"question": "What should a farmer do if an order is delayed?"}'
```

Expected response:

```json
{ "response": "If an order is delayed, the farmer should …" }
```

### Start the Streamlit UI

In a **second terminal** (with the virtual environment active):

```bash
python -m streamlit run app.py
```

Open `http://localhost:8501` in your browser.

---

## LangSmith Logging & Tracing

LangSmith is enabled as long as `LANGCHAIN_TRACING_V2=true` and
`LANGCHAIN_API_KEY` are set in `.env`.  No extra code changes are needed —
LangChain reads these variables automatically.

**What gets traced:**
- Retriever span (Pinecone similarity search + returned chunks)
- LLM span (prompt sent, tokens used, response)
- Chain span (end-to-end ConversationalRetrievalChain)

**Run metadata attached to every trace:**
```python
run_name = "customer-support-rag"
tags     = ["customer-support", "pinecone"]
metadata = { "project": "customer-support-chatbot", "vector_store": "pinecone" }
```

**Viewing traces:**
1. Go to [https://smith.langchain.com/](https://smith.langchain.com/)
2. Open the project named **customer-support-chatbot**
3. Each `/ask` request appears as a separate run with full chain, retriever, and LLM spans

---

## Smoke Test

```bash
python scripts/validate_rag.py "What should a farmer do if an order is delayed?"
```

---

## API Reference

### `POST /ask`

Request body:
```json
{ "question": "string" }
```

Successful response:
```json
{ "response": "string" }
```

Error response:
```json
{ "error": "string" }
```

### `GET /`

```json
{ "message": "Customer Support Chatbot API is running" }
```

---

## Troubleshooting

| Problem | Fix |
|---|---|
| `PINECONE_API_KEY` missing error | Fill in `PINECONE_API_KEY` in `.env` |
| `Index not found` error at startup | Run `python scripts/ingest_pinecone.py` first |
| Dimension mismatch on index creation | Make sure `PINECONE_DIMENSION` matches your embedding model |
| Streamlit shows "Backend offline" | Start FastAPI first: `uvicorn main:app --reload` |
| LangSmith traces not appearing | Check `LANGCHAIN_TRACING_V2=true` and `LANGCHAIN_API_KEY` in `.env` |
| Slow first response | Embedding model downloads on first run; subsequent calls are cached |
| `NativeCommandError` in PowerShell | Cosmetic only — uvicorn INFO logs go to stderr; the server runs fine. Ignore or use `customer_env\Scripts\uvicorn main:app --reload` directly |

---

## Key Design Decisions

- **Ingestion is separate from chat runtime.** `ingest_pinecone.py` is run
  manually (or in CI). The chat API never rebuilds or re-indexes the PDF.
- **Resources are cached per process.** The LLM, vector store, retriever, and
  QA chain are built once via `lru_cache` and reused across all requests.
- **FastAPI is the authoritative backend.** Both the Streamlit UI and any
  external REST client call the same `/ask` endpoint.
- **Conversation history lives in the Streamlit session.** The backend is
  stateless per request; multi-turn display happens in the browser.
- **LangSmith env vars are loaded at import time** in `tech/config.py` so
  tracing is active before any chain is constructed.
