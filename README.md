# Enterprise-Grade RAG System – Lead Gen AI Engineer Assignment

This project demonstrates a **senior / staff-level GenAI engineering approach** with real-world production concerns:
auth, rate limiting, hybrid retrieval, routing, observability, and evaluation.

---

## Key Capabilities
- API Key–based authentication
- Rate limiting (per API key)
- Hybrid retrieval (BM25 + Vector)
- Multi-index routing (by document type / topic)
- Persistent FAISS indexes
- Token & latency observability
- RAGAS evaluation hooks
- Dockerized & testable

---

## Architecture Overview
```
Client
  │
  ▼
FastAPI
 ├── Auth & Rate Limiter
 ├── Router (Index Selection)
 ├── Hybrid Retriever
 │   ├── BM25 (keyword)
 │   └── FAISS (semantic)
 ├── Context Assembler (token budget)
 ├── LLM Gateway (observability)
 └── Evaluation Hooks (RAGAS)
```

---

## RAG Design Decisions

### Hybrid Search
- BM25 for precision on exact terms
- Vector search for semantic recall
- Score fusion (union + rerank-ready)

### Multi-Index Routing
- Index per dataset/topic
- Query routed using metadata & heuristics

### Guardrails
- Similarity thresholds
- Grounded-only answers
- Low-confidence refusal

---

## Observability
- Latency tracking per request
- Token usage logging
- Retrieval hit counts

---

## Evaluation
- RAGAS hooks for:
  - Faithfulness
  - Context precision
  - Answer relevancy

---

## Running Locally
```bash
docker compose up --build
```

Swagger:
http://localhost:8000/docs

---

## With More Time
- Distributed vector DB
- Async ingestion
- Streaming
- Tracing via OpenTelemetry