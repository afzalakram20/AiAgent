"""Example MCP tool implementations for the AI Gateway."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict


@dataclass
class EchoTool:
    """Simple echo tool demonstrating the MCPTool protocol."""

    name: str = "echo"

    async def run(self, **kwargs: Any) -> Dict[str, Any]:
        message = kwargs.get("message", "")
        return {"echo": message}
