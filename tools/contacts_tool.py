"""Fetches a company's decision-maker contacts/emails from Hunter.io."""

import logging
import os

import requests
from dotenv import load_dotenv

import config

load_dotenv()

logger = logging.getLogger(__name__)


def find_contacts(company):
    """Fetches decision-maker emails for a company name."""
    api_key = os.getenv("HUNTER_API_KEY")
    if not api_key:
        raise RuntimeError("HUNTER_API_KEY is not set in .env.")

    logger.info("find_contacts: company=%r", company)
    params = {"company": company, "api_key": api_key, "limit": config.HUNTER_LIMIT}
    res = requests.get(config.HUNTER_URL, params=params, timeout=30)
    res.raise_for_status()
    emails = res.json().get("data", {}).get("emails", [])
    logger.info("find_contacts: returned %d contacts", len(emails))

    if not emails:
        return "No contacts were found for this company."

    return [
        {
            "name": f"{e.get('first_name', '')} {e.get('last_name', '')}".strip(),
            "position": e.get("position") or "",
            "email": e.get("value", ""),
            "confidence": e.get("confidence", ""),
        }
        for e in emails
    ]
