"""Builds the LangGraph checkpointer for conversation memory.

Two backends (choose via config.MEMORY_BACKEND):
  - "memory" : in RAM (lost on restart)                -> Level 1
  - "sqlite" : persistent in a file (kept on restart)  -> Level 2
"""

import sqlite3

from langgraph.checkpoint.memory import MemorySaver
from langgraph.checkpoint.sqlite import SqliteSaver

import config


def get_checkpointer():
    """Returns the memory checkpointer based on config."""
    if config.MEMORY_BACKEND == "memory":
        return MemorySaver()
    if config.MEMORY_BACKEND == "sqlite":
        # check_same_thread=False -> safe with Streamlit's multiple threads
        conn = sqlite3.connect(config.MEMORY_DB, check_same_thread=False)
        return SqliteSaver(conn)
    raise ValueError(f"Unknown MEMORY_BACKEND: {config.MEMORY_BACKEND}")
