"""State shared by the LangGraph workflow."""

from typing import Annotated, TypedDict
from langgraph.graph.message import add_messages
from langchain_core.messages import BaseMessage


class AgentState(TypedDict):
    # add_messages appends new messages instead of replacing conversation history.
    messages: Annotated[list[BaseMessage], add_messages]
