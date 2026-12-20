"""Define the LLM and the tools available to the IT support agent."""

import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.tools import tool

from tools.knowledge_search import search_knowledge
from tools.ticket_lookup import lookup_tickets
from tools.ticket_creation import create_ticket

load_dotenv()


@tool
def knowledge_search_tool(query: str) -> dict:
    """Search the local IT knowledge base for help articles about an IT issue."""
    return search_knowledge(query)


@tool
def ticket_lookup_tool(employee_id: str = "", ticket_id: str = "") -> dict:
    """Look up existing IT support tickets using an employee ID or ticket ID."""
    return lookup_tickets(employee_id=employee_id or None, ticket_id=ticket_id or None)


@tool
def ticket_creation_tool(
    employee_id: str = "",
    category: str = "",
    description: str = "",
    priority: str = "Medium"
) -> dict:
    """Create an IT support ticket. Employee ID, category and description are required."""
    return create_ticket(
        employee_id=employee_id,
        category=category,
        description=description,
        priority=priority
    )


IT_TOOLS = [
    knowledge_search_tool,
    ticket_lookup_tool,
    ticket_creation_tool
]


def get_llm():
    """Create the OpenAI chat model and make the IT tools available to it."""
    if not os.getenv("OPENAI_API_KEY"):
        raise ValueError(
            "OPENAI_API_KEY is missing. Add your API key to the .env file."
        )

    model_name = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
    llm = ChatOpenAI(model=model_name, temperature=0)
    return llm.bind_tools(IT_TOOLS)
