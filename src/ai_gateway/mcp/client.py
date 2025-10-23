"""Stub classes for integrating Model Context Protocol (MCP) providers."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, Protocol


class MCPTool(Protocol):
    """Minimal protocol describing a tool available via MCP."""

    name: str

    async def run(self, **kwargs: Any) -> Dict[str, Any]:
        """Execute the tool with keyword arguments."""


@dataclass
class MCPClient:
    """Lightweight placeholder client for MCP interactions."""

    tools: Dict[str, MCPTool]

    async def invoke(self, tool_name: str, **kwargs: Any) -> Dict[str, Any]:
        """Invoke an MCP tool, raising if the tool is unknown."""
        if tool_name not in self.tools:
            raise KeyError(f"Unknown MCP tool: {tool_name}")
        tool = self.tools[tool_name]
        return await tool.run(**kwargs)
