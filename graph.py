from typing import Iterable

from langgraph.graph import StateGraph, END
from langgraph.prebuilt import ToolNode
from langgraph.checkpoint.memory import MemorySaver

from langchain_core.messages import AIMessage, BaseMessage

from state import AppState


def create_react_graph(model, tools: Iterable):
    """
    Grafo ReAct:
    Agent -> Tools -> Agent
    """
    tool_node = ToolNode(list(tools))

    def call_model(state: AppState):
        response = model.invoke(state["messages"])

        return {
            "messages": [response],
            "steps": state.get("steps", 0) + 1,
        }

    def should_continue(state: AppState) -> str:
        last: BaseMessage = state["messages"][-1]

        if isinstance(last, AIMessage) and last.tool_calls:
            return "continue"

        return "end"

    graph = StateGraph(AppState)

    graph.add_node("agent", call_model)
    graph.add_node("tools", tool_node)

    graph.set_entry_point("agent")

    graph.add_conditional_edges(
        "agent",
        should_continue,
        {
            "continue": "tools",
            "end": END,
        },
    )

    graph.add_edge("tools", "agent")

    checkpointer = MemorySaver()
    return graph.compile(checkpointer=checkpointer)
