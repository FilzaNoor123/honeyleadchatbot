"""FastAPI backend for the lead-gen chatbot (serves the web UI + streaming /chat)."""

from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import HTMLResponse, StreamingResponse
from pydantic import BaseModel

from agent.log_setup import setup_logging
from agent.loop import stream_events, get_history
from agent.chats import add_chat, list_chats

setup_logging()

app = FastAPI(title="Lead-Gen Chatbot")
_INDEX = Path(__file__).parent / "static" / "index.html"


class ChatRequest(BaseModel):
    message: str
    thread_id: str


@app.get("/", response_class=HTMLResponse)
def index():
    return _INDEX.read_text(encoding="utf-8")


@app.post("/chat")
def chat(req: ChatRequest):
    """Streams the assistant's answer token-by-token as plain text."""
    add_chat(req.thread_id, req.message)  # first message becomes the chat's title

    def generate():
        for kind, payload in stream_events(req.message, req.thread_id):
            if kind == "token":
                yield payload

    return StreamingResponse(generate(), media_type="text/plain; charset=utf-8")


@app.get("/history/{thread_id}")
def history(thread_id: str):
    """Returns the saved conversation for a thread."""
    return [{"role": role, "text": text} for role, text in get_history(thread_id)]


@app.get("/chats")
def chats():
    """Returns all saved chats (newest first) for the sidebar."""
    return [{"thread_id": tid, "title": title} for tid, title in list_chats()]
