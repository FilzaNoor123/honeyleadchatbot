"""All chatbot settings/thresholds (no secrets — secrets live in .env)."""

# ---- OpenRouter / LLM ----
OPENROUTER_BASE_URL = "https://openrouter.ai/api/v1"
MODEL = "openai/gpt-oss-120b"
MAX_TOKENS = 4096             # max length of the model's answer (not the context window)
AGENT_RECURSION_LIMIT = 12    # hard cap on agent steps (stops runaway tool-call loops)

# ---- Memory (conversation history) ----
MEMORY_BACKEND = "sqlite"    # "sqlite" = persistent on disk, "memory" = RAM only
MEMORY_DB = "memory.db"      # file for the sqlite backend

# ---- Jooble (jobs tool) ----
# Each Jooble API key is tied to one country's site, so we route by country
# (the model provides the country; no hardcoded city lists needed).
JOOBLE_URL = "https://jooble.org/api/{key}"  # default (US key)

_JOOBLE_PK = {"env": "JOOBLE_PK_KEY", "url": "https://pk.jooble.org/api/{key}"}
_JOOBLE_UK = {"env": "JOOBLE_UK_KEY", "url": "https://uk.jooble.org/api/{key}"}
_JOOBLE_AE = {"env": "JOOBLE_AE_KEY", "url": "https://ae.jooble.org/api/{key}"}
_JOOBLE_SA = {"env": "JOOBLE_SA_KEY", "url": "https://sa.jooble.org/api/{key}"}
JOOBLE_REGIONS = {
    "pakistan": _JOOBLE_PK,
    "united kingdom": _JOOBLE_UK, "uk": _JOOBLE_UK,
    "england": _JOOBLE_UK, "britain": _JOOBLE_UK, "great britain": _JOOBLE_UK,
    "united arab emirates": _JOOBLE_AE, "uae": _JOOBLE_AE,
    "dubai": _JOOBLE_AE, "abu dhabi": _JOOBLE_AE,
    "saudi arabia": _JOOBLE_SA, "saudi": _JOOBLE_SA, "ksa": _JOOBLE_SA,
}
JOOBLE_DEFAULT_LOCATION = "United States"
JOOBLE_MAX_RESULTS = 10

# ---- NewsAPI (funding tool) ----
NEWSAPI_URL = "https://newsapi.org/v2/everything"
NEWSAPI_LANGUAGE = "en"
NEWSAPI_MAX_RESULTS = 15     # how many articles to return (max 100)

# ---- Hunter (contacts tool) ----
HUNTER_URL = "https://api.hunter.io/v2/domain-search"
HUNTER_LIMIT = 5             # how many contacts per company
