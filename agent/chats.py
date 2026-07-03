"""Chat list (for the sidebar): thread_id -> title, stored in sqlite.

This is only for showing the sidebar; the actual conversation lives in the
LangGraph checkpointer (memory.db). Title = the chat's first user message.
"""

import sqlite3
from datetime import datetime

import config


def _conn():
    return sqlite3.connect(config.MEMORY_DB, check_same_thread=False)


def _ensure():
    with _conn() as c:
        c.execute(
            "CREATE TABLE IF NOT EXISTS chats "
            "(thread_id TEXT PRIMARY KEY, title TEXT, created TEXT)"
        )


def add_chat(thread_id, title):
    """Adds a new chat; if it already exists the title is unchanged (first message is the title)."""
    _ensure()
    with _conn() as c:
        c.execute(
            "INSERT OR IGNORE INTO chats VALUES (?, ?, ?)",
            (thread_id, title[:60], datetime.now().isoformat()),
        )


def list_chats():
    """Returns all chats newest-first as [(thread_id, title), ...]."""
    _ensure()
    with _conn() as c:
        return c.execute(
            "SELECT thread_id, title FROM chats ORDER BY created DESC"
        ).fetchall()
