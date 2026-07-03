"""Fetches job openings from Jooble."""

import logging
import os

import requests
from dotenv import load_dotenv

import config

load_dotenv()

logger = logging.getLogger(__name__)


def _pick_region(country):
    """Pick (api_key, url) by country; default to US (JOOBLE_URL)."""
    region = config.JOOBLE_REGIONS.get((country or "").strip().lower())
    if region:
        key = os.getenv(region["env"])
        if not key:
            raise RuntimeError(f"{region['env']} is not set in .env.")
        return key, region["url"]
    key = os.getenv("JOOBLE_KEY")
    if not key:
        raise RuntimeError("JOOBLE_KEY is not set in .env.")
    return key, config.JOOBLE_URL


def search_jobs(keywords, location=None, country=None):
    """Searches Jooble for jobs and returns a clean list."""
    api_key, url = _pick_region(country)

    logger.info("search_jobs: keywords=%r location=%r country=%r", keywords, location, country)
    payload = {
        "keywords": keywords,
        "location": location or config.JOOBLE_DEFAULT_LOCATION,
    }
    res = requests.post(url.format(key=api_key), json=payload, timeout=30)
    res.raise_for_status()
    jobs = res.json().get("jobs", [])[: config.JOOBLE_MAX_RESULTS]
    logger.info("search_jobs: returned %d jobs", len(jobs))

    if not jobs:
        return "No job openings were found for this search."

    return [
        {
            "company": j.get("company") or "Unknown",
            "title": j.get("title", ""),
            "location": j.get("location", ""),
            "link": j.get("link", ""),
        }
        for j in jobs
    ]
