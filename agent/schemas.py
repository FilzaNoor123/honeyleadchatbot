"""The 3 tools for LangGraph (LangChain tool objects)."""

from langchain_core.tools import tool

from tools import jobs_tool, funding_tool, contacts_tool


@tool
def search_jobs(keywords: str, location: str = "", country: str = "") -> list:
    """Find job openings at companies. Use when the user asks about roles,
    hiring, or job openings. keywords = role or skill (e.g. 'software
    engineer'); location = city or state (optional, e.g. 'Lahore', 'Texas');
    country = the country of that location (e.g. 'United States', 'Pakistan',
    'United Kingdom') - always set it so the search hits the right region."""
    return jobs_tool.search_jobs(keywords, location or None, country or None)


@tool
def search_funding(query: str) -> list:
    """Find funding rounds, acquisitions and M&A news. Use when the user asks
    about funding, investment, or acquisitions. query = search keywords
    (e.g. 'AI startup funding')."""
    return funding_tool.search_funding(query)


@tool
def find_contacts(company: str) -> list:
    """Find decision-maker emails/contacts at a company. Use when the user
    asks for people, emails, or contacts at a company. company = company name
    (e.g. 'Stripe')."""
    return contacts_tool.find_contacts(company)


TOOLS = [search_jobs, search_funding, find_contacts]
