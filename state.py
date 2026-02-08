from typing import Sequence, Annotated
from typing_extensions import TypedDict

from langchain_core.messages import BaseMessage
from langgraph.graph.message import add_messages


class AppState(TypedDict):
    """
    Estado global do agente
    """
    messages: Annotated[Sequence[BaseMessage], add_messages]
    steps: int
