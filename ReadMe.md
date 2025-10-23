# AI Gateway Boilerplate

This project provides a starting point for building an AI Gateway using **FastAPI**, **LangGraph**, and **Model Context Protocol (MCP)** integration stubs.

## Features

- FastAPI application scaffold with a `/api/gateway` endpoint.
- In-memory CRUD API for managing stored gateway prompts at `/api/gateway/records`.
- LangGraph workflow demonstrating stateful prompt processing.
- MCP client and tool stubs ready for integration with real providers.
- Pytest-based unit test showcasing the gateway workflow.

## Getting Started

1. Install dependencies:

   ```bash
   pip install -e .[dev]
   ```

2. Run the development server:

   ```bash
   uvicorn ai_gateway.app:app --reload
   ```

3. Execute the tests:

   ```bash
   pytest
   ```
