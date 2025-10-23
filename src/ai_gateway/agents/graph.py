"""LangGraph workflow scaffolding for the AI Gateway."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Dict

from langgraph.graph import END, START, StateGraph
from langgraph.graph.graph import CompiledGraph
from typing_extensions import TypedDict


class GatewayState(TypedDict, total=False):
    """Typed state container for the LangGraph pipeline."""

    prompt: str
    response: str


@dataclass
class LangGraphGateway:
    """Bootstrap a simple LangGraph workflow used by the FastAPI gateway."""

    def __post_init__(self) -> None:
        self._graph = self._build_graph()

    def _build_graph(self) -> CompiledGraph:
        graph = StateGraph(GatewayState)

        def collect_prompt(state: GatewayState) -> GatewayState:
            prompt = state.get("prompt")
            if not prompt:
                raise ValueError("Prompt is required")
            state["response"] = f"Echo: {prompt}"
            return state

        graph.add_node("collector", collect_prompt)
        graph.add_edge(START, "collector")
        graph.add_edge("collector", END)

        return graph.compile()

    def run(self, *, prompt: str) -> str:
        """Execute the graph and return the resulting response string."""
        state: Dict[str, str] = {"prompt": prompt}
        result = self._graph.invoke(state)
        return result["response"]
