"""Builds the LangChain chat model for OpenRouter."""

import os

from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

import config

load_dotenv()


def get_model():
    """Returns the OpenRouter chat model; fail-fast if the key is missing."""
    api_key = os.getenv("OPENROUTER_API_KEY")
    if not api_key:
        raise RuntimeError("OPENROUTER_API_KEY is not set in .env.")
    return ChatOpenAI(
        base_url=config.OPENROUTER_BASE_URL,
        api_key=api_key,
        model=config.MODEL,
        max_tokens=config.MAX_TOKENS,
    )
