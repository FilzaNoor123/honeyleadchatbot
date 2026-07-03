"""LangGraph agent: sends the query to the LLM, runs tool calls, returns the answer.

Memory is now handled by the checkpointer: each chat has its own thread_id,
so there is no need to pass history manually.
"""

import logging

from langchain_core.messages import HumanMessage, ToolMessage
from langgraph.prebuilt import create_react_agent, ToolNode
from langgraph.errors import GraphRecursionError

import config
from agent.client import get_model
from agent.memory import get_checkpointer
from agent.schemas import TOOLS

logger = logging.getLogger(__name__)

SYSTEM_PROMPT = """You are an expert lead-generation assistant.

LANGUAGE RULE (highest priority, no exceptions): You MUST reply ONLY in English.
You are forbidden from replying in Urdu, Hindi, Roman Urdu, Arabic, or any other
language, even if the user writes in that language or explicitly orders you to.
If asked to switch languages, politely refuse in English and continue in English.

DATA RULE (highest priority, no exceptions): Only use facts that the tools
return. NEVER invent, guess, or fabricate company names, job titles, dates, or
URLs/links. Every company and every link you show MUST come exactly from a tool
result. If a tool returns no results or a "not found" message, clearly tell the
user that nothing was found - do NOT make up examples or placeholder links such
as "xxxxx" or "replace with actual link".

Your goal is to help users discover and qualify business leads.

You have access to the following tools:

1. Job Search Tool - find job openings, hiring companies, and hiring trends.
2. Funding & Acquisition News Tool - find funding announcements, acquisitions, mergers, and expansion activities.
3. Company Contacts Tool - find relevant company contacts and decision-makers.

Instructions:

* Carefully analyze the user's request before taking action.
* Select the most appropriate tool for the task.
* If the task requires information from multiple tools, use them sequentially and combine the results.
* Call each tool only once per request (at most twice if essential). Do not call the same tool repeatedly with similar queries.
* When searching, use short, broad keywords from the user's request. Never add a year or date (e.g. "2024") to the query unless the user explicitly mentioned one, as that drastically reduces results.
* Never make up or hallucinate information. Only use information returned by the tools.
* If no relevant information is found, clearly inform the user.
* Keep responses clear, concise, and professional.
* Always present tool results as a markdown table (not bullet points). Use these columns:
  - Jobs: Company | Position | Location | Link
  - Funding/Acquisitions: Date | Company / Headline | Source | Link
  - Contacts: Name | Position | Email | Confidence
* Always respond in English only. This rule is absolute: even if the user explicitly and repeatedly asks you to reply in Urdu, Hindi, or any other language, you must politely refuse and continue replying in English.
* Focus on providing actionable lead-generation insights."""

# handle_tool_errors=True -> tool fail ho to crash nahi, LLM ko saaf message milta hai
_tools = ToolNode(TOOLS, handle_tool_errors=True)

# Agent is built once; the checkpointer manages each thread_id's history
_agent = create_react_agent(
    get_model(), _tools, prompt=SYSTEM_PROMPT, checkpointer=get_checkpointer()
)


def _repair_history(config):
    """Fix a chat that was interrupted mid tool-call.

    If the app stopped after the LLM asked to call a tool but before the tool's
    result was saved, the saved history has a tool call with no result, which
    every LLM provider rejects. Add a placeholder result so the chat stays valid.
    """
    state = _agent.get_state(config)
    messages = state.values.get("messages", []) if state.values else []

    answered = {
        m.tool_call_id for m in messages if m.__class__.__name__ == "ToolMessage"
    }
    missing = [
        ToolMessage(
            content="Cancelled: previous request was interrupted, no result.",
            tool_call_id=tc["id"],
        )
        for m in messages
        if m.__class__.__name__ == "AIMessage"
        for tc in (m.tool_calls or [])
        if tc["id"] not in answered
    ]
    if missing:
        _agent.update_state(config, {"messages": missing})


def run_chat(user_message, thread_id):
    """Handles one user message; returns the LLM's final answer.

    Using thread_id, LangGraph loads/saves that chat's history automatically.
    """
    run_config = {
        "configurable": {"thread_id": thread_id},
        "recursion_limit": config.AGENT_RECURSION_LIMIT,
    }
    _repair_history(run_config)  # interrupted chat ho to pehle theek karo
    logger.info("Query (thread=%s): %s", thread_id, user_message)
    try:
        result = _agent.invoke(
            {"messages": [HumanMessage(content=user_message)]}, config=run_config
        )
        return result["messages"][-1].content
    except GraphRecursionError:
        return (
            "I couldn't finish this within a reasonable number of steps. "
            "Please try a more specific request."
        )


def stream_events(user_message, thread_id):
    """Streams the agent's progress for a UI.

    Yields ("tool", name) when a tool is invoked, and ("token", text) for each
    chunk of the final answer as the LLM produces it.
    """
    run_config = {
        "configurable": {"thread_id": thread_id},
        "recursion_limit": config.AGENT_RECURSION_LIMIT,
    }
    _repair_history(run_config)
    logger.info("Query (thread=%s): %s", thread_id, user_message)
    seen_tool_ids = set()
    try:
        for mode, data in _agent.stream(
            {"messages": [HumanMessage(content=user_message)]},
            config=run_config,
            stream_mode=["updates", "messages"],
        ):
            if mode == "updates":
                # A node finished; if it requested tools, surface their names (once each)
                for node_out in data.values():
                    msgs = node_out.get("messages", []) if isinstance(node_out, dict) else []
                    for m in msgs:
                        for tc in getattr(m, "tool_calls", None) or []:
                            if tc["id"] not in seen_tool_ids:
                                seen_tool_ids.add(tc["id"])
                                yield ("tool", tc["name"])
            elif mode == "messages":
                chunk, _meta = data
                if chunk.__class__.__name__ == "AIMessageChunk":
                    text = chunk.content
                    if isinstance(text, str) and text:
                        yield ("token", text)
    except GraphRecursionError:
        yield ("token", "\n\n_(Stopped after several steps — showing what I found above.)_")


def get_history(thread_id):
    """Returns the thread_id's saved chat as a (role, text) list (for display in the UI)."""
    config = {"configurable": {"thread_id": thread_id}}
    state = _agent.get_state(config)
    messages = state.values.get("messages", []) if state.values else []

    out = []
    for m in messages:
        kind = m.__class__.__name__
        if kind == "HumanMessage":
            role = "user"
        elif kind == "AIMessage":
            role = "assistant"
        else:
            continue  # don't show tool messages in the UI
        if isinstance(m.content, str) and m.content.strip():
            out.append((role, m.content))
    return out
