"""FastAPI application entry point for the AI Gateway service."""
from __future__ import annotations

from fastapi import FastAPI

from .routes.gateway import router as gateway_router


def create_app() -> FastAPI:
    """Create and configure the FastAPI application."""
    app = FastAPI(
        title="AI Gateway",
        description=(
            "Gateway service exposing LangGraph-powered AI workflows "
            "through a simple HTTP interface."
        ),
        version="0.1.0",
    )

    app.include_router(gateway_router, prefix="/api", tags=["gateway"])

    return app


app = create_app()
