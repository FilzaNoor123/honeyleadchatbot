"""Fetches funding / acquisition news from NewsAPI."""

import logging
import os

import requests
from dotenv import load_dotenv

import config

load_dotenv()

logger = logging.getLogger(__name__)


def search_funding(query):
    """Searches NewsAPI (article titles) for funding/acquisition news."""
    api_key = os.getenv("NEWSAPI_KEY")
    if not api_key:
        raise RuntimeError("NEWSAPI_KEY is not set in .env.")

    logger.info("search_funding: query=%r", query)
    params = {
        # "q" searches title + body (broad); "qInTitle" was too strict (often 0 results)
        "q": query,
        "language": config.NEWSAPI_LANGUAGE,
        "sortBy": "publishedAt",
        "pageSize": config.NEWSAPI_MAX_RESULTS,
        "apiKey": api_key,
    }
    res = requests.get(config.NEWSAPI_URL, params=params, timeout=30)

    if res.status_code == 429:
        raise RuntimeError(
            "NewsAPI rate limit reached. Do not call this tool again right now; "
            "tell the user that funding news is temporarily unavailable and to "
            "try again later."
        )
    res.raise_for_status()

    articles = res.json().get("articles", [])
    logger.info("search_funding: returned %d articles", len(articles))

    if not articles:
        return "No funding or acquisition news was found for this query."

    return [
        {
            "title": a.get("title", ""),
            "source": (a.get("source") or {}).get("name", ""),
            "date": a.get("publishedAt", ""),
            "url": a.get("url", ""),
        }
        for a in articles
    ]
