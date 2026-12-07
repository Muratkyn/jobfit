# jobfit

A job-hunt assistant: upload your CV and job descriptions, then ask questions such as
*"How well do I match this role?"* or *"Which of my projects should I highlight?"*.
Answers are grounded in your own documents (RAG) and cite their sources.
The same tools are exposed over MCP, so Claude Desktop / Claude Code can use them directly.

**Stack:** Python 3.12 · FastAPI · Pydantic · local embeddings · Claude API · MCP · pytest · uv

## Quick start

```bash
uv sync                                  # install dependencies
uv run fastapi dev src/jobfit/main.py    # start the API with auto-reload
uv run pytest                            # run the tests
```

Then open http://127.0.0.1:8000/docs.

## Roadmap

- [x] **M1 – Foundations:** project setup, FastAPI app, config, tests
- [ ] **M2 – Documents:** upload CVs / job descriptions, split them into chunks
- [ ] **M3 – Retrieval:** embeddings, a vector store, `/search` endpoint
- [ ] **M4 – Generation:** `/ask` endpoint that sends the retrieved chunks to Claude and returns an answer with citations
- [ ] **M5 – MCP server:** expose `search_documents` and `match_job` as MCP tools
- [ ] **M6 – Product polish:** evals, Docker, CI, a deployed demo
