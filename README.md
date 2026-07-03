# Lead-Gen Chatbot (MVP)

Terminal chatbot jo OpenRouter (gpt-oss-120b) use karta hai aur 3 tools se
runtime pe data laata hai:

- **search_jobs** — Jooble se job openings
- **search_funding** — NewsAPI se funding/acquisition news
- **find_contacts** — Hunter.io se company contacts

## Setup

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows
pip install -r requirements.txt
```

`.env` mein keys daalein (`.env.example` dekhein):

```
OPENROUTER_API_KEY=...
JOOBLE_KEY=...
HUNTER_API_KEY=...
NEWSAPI_KEY=...
```

## Chalao

Terminal version:
```bash
python main.py
```

Web UI (FastAPI):
```bash
uvicorn api:app --reload --port 8000
```
Then open http://localhost:8000

## Structure

```
config.py        # settings/thresholds (no secrets)
main.py          # entry point (terminal REPL)
tools/           # data sources (jobs, funding, contacts)
agent/           # chatbot brain (client, schemas, loop)
```
