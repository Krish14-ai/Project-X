# Agentic RAG Assistant — 4-Week Project Plan

**Goal:** Flagship portfolio project for AI Engineer / GenAI internship applications.
**One-liner:** Cited-answer Q&A agent over a real corpus that routes queries, grades its own retrieval, rewrites bad queries, and ships with measured quality metrics.
**Stack:** Python · LangChain v1 (`create_agent`) · Chroma or pgvector · FastAPI · Streamlit · Docker · LangSmith · RAGAS
**Rule:** Ship a working baseline early. Every week ends with something runnable and committed.

---

## Definition of Done

- [ ] Live deployed URL + demo GIF in README
- [ ] Eval table: naive RAG vs hybrid vs agentic (real numbers)
- [ ] 50–100 question golden set committed to repo
- [ ] Clean README: architecture diagram, setup, results, limitations
- [ ] Resume bullet written with actual metrics

---

## Week 1 — Foundations + Baseline RAG

| Day | Task | Output |
|---|---|---|
| 1 | Pick corpus (docs / arXiv papers / domain PDFs). Create repo, folder structure, `.env`, `requirements.txt` | Repo skeleton |
| 2 | Study: prompt templates, LCEL basics | Notes + small chain |
| 3 | Study: structured output (Pydantic) | Answer schema: `answer`, `citations[]` |
| 4 | Study: tools + `create_agent` basics | Toy agent with 1 tool |
| 5 | Ingestion: loaders, cleaning, metadata | `ingest.py` |
| 6 | Chunking (recursive, size/overlap experiments), embeddings, vector store | Indexed corpus |
| 7 | Naive RAG baseline with citations. Buffer/catch-up | **Milestone: baseline answers questions** |

## Week 2 — Better Retrieval + Eval Foundation

| Day | Task | Output |
|---|---|---|
| 8 | Build golden set v1: 30 questions + reference answers + source docs | `eval/golden.jsonl` |
| 9 | Set up RAGAS (faithfulness, answer relevancy, context precision/recall) | `eval/run_eval.py` |
| 10 | Run baseline eval, record numbers | Baseline row in results table |
| 11 | Add BM25 + dense hybrid retrieval (RRF fusion) | `retriever_hybrid.py` |
| 12 | Add reranker (cross-encoder / Cohere / BGE) | Reranked retrieval |
| 13 | Chunking + metadata-filter experiments | Notes on what helped |
| 14 | Re-run eval. Expand golden set to 50+. Buffer | **Milestone: hybrid beats baseline (or you know why not)** |

## Week 3 — Agentic Layer

| Day | Task | Output |
|---|---|---|
| 15 | Tools: `search_docs`, `get_doc_section` | Tools with typed schemas |
| 16 | Query router (answer directly / retrieve / refuse out-of-scope) | Router logic |
| 17 | `grade_retrieval` (relevance check on retrieved chunks) | Grader node/tool |
| 18 | `rewrite_query` loop with max-iteration cap | Corrective loop |
| 19 | Middleware: logging, retries, guardrails (prompt-injection, scope) | Middleware stack |
| 20 | LangSmith tracing on everything | Trace links for debugging |
| 21 | Full agentic eval vs hybrid vs naive. Buffer | **Milestone: agentic results table** |

## Week 4 — Ship + Polish

| Day | Task | Output |
|---|---|---|
| 22 | FastAPI: `/ask`, `/health`, streaming endpoint | Working API |
| 23 | Streamlit UI: chat, citations panel, retrieved-chunk viewer | Working UI |
| 24 | Dockerize, env handling, basic tests (ingest, retrieval, API) | `docker compose up` works |
| 25 | Deploy (Render / Railway / HF Spaces) | Live URL |
| 26 | Error analysis: 10 failure cases + what you'd fix | `docs/failure-analysis.md` |
| 27 | README: architecture diagram, results table, limitations, demo GIF | Polished README |
| 28 | Resume bullet, portfolio entry, LinkedIn/GitHub post. Buffer | **Project complete** |

---

## Repo Structure

```
agentic-rag/
├── app/
│   ├── api.py            # FastAPI
│   ├── agent.py          # create_agent + middleware
│   ├── tools.py
│   ├── retrieval.py      # dense, BM25, hybrid, rerank
│   └── schemas.py        # Pydantic models
├── ingest/ingest.py
├── eval/
│   ├── golden.jsonl
│   └── run_eval.py
├── ui/streamlit_app.py
├── docs/                 # architecture.png, failure-analysis.md
├── tests/
├── Dockerfile
├── docker-compose.yml
└── README.md
```

---

## Results Table (fill as you go)

| Variant | Faithfulness | Answer Relevancy | Context Precision | Context Recall | Avg Latency |
|---|---|---|---|---|---|
| Naive RAG | | | | | |
| + Hybrid + Rerank | | | | | |
| + Agentic (grade/rewrite) | | | | | |

---

## Papers (read for notes)

| Paper | Link | Why |
|---|---|---|
| RAG (Lewis et al., 2020) | https://arxiv.org/abs/2005.11401 | Foundation |
| ReAct (Yao et al., 2022) | https://arxiv.org/abs/2210.03629 | Agent reasoning + tool use |
| Self-RAG (Asai et al., 2023) | https://arxiv.org/abs/2310.11511 | Self-reflective retrieval |
| Corrective RAG (Yan et al., 2024) | https://arxiv.org/abs/2401.15884 | Grade + rewrite loop |
| RAGAS (Es et al., 2023) | https://arxiv.org/abs/2309.15217 | Eval metrics |

---

## Weekly Checklist

- [ ] **W1:** Baseline RAG answers with citations
- [ ] **W2:** Golden set + eval running + hybrid/rerank measured
- [ ] **W3:** Agentic loop working + traced + evaluated
- [ ] **W4:** Deployed + README + resume bullet

## Risk Controls

| Risk | Mitigation |
|---|---|
| Scope creep | No new features after Day 21 |
| Falling behind | Days 7, 14, 21, 28 are buffers. Cut reranker or guardrails first |
| Pre-v1 tutorials | Stick to `create_agent` patterns from LangChain v1 docs |
| Costs | Small corpus, cache embeddings, cheap model for grading |
| Eval too weak | Hand-verify at least 20 golden answers |

## Resume Bullet (fill in)

> Built an agentic RAG system (LangChain v1, FastAPI) over **N** documents; hybrid retrieval + reranking and a grade-and-rewrite loop improved faithfulness from **X → Y** on a **N**-question eval set; deployed with Docker at **URL**.

## Daily Log

| Date | Done | Blockers | Next |
|---|---|---|---|
| | | | |