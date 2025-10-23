"""API routes for interacting with LangGraph workflows."""
from __future__ import annotations

from typing import Dict
from uuid import UUID, uuid4

from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel

from ..agents.graph import LangGraphGateway

router = APIRouter()


class GatewayRequest(BaseModel):
    """Request payload for invoking the LangGraph pipeline."""

    prompt: str


class GatewayResponse(BaseModel):
    """Response returned from the LangGraph pipeline."""

    result: str


class GatewayRecord(BaseModel):
    """Persistent representation of a stored gateway prompt/response."""

    id: UUID
    prompt: str
    response: str | None = None


class GatewayCreate(BaseModel):
    """Payload for creating a new stored gateway record."""

    prompt: str
    response: str | None = None


class GatewayUpdate(BaseModel):
    """Payload for updating an existing gateway record."""

    prompt: str | None = None
    response: str | None = None


_records: Dict[UUID, GatewayRecord] = {}


def _get_record_or_404(record_id: UUID) -> GatewayRecord:
    """Retrieve a record or raise a 404 error if it does not exist."""

    record = _records.get(record_id)
    if record is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Gateway record not found"
        )
    return record


@router.post("/gateway", response_model=GatewayResponse)
async def invoke_gateway(request: GatewayRequest) -> GatewayResponse:
    """Execute the gateway LangGraph and return the structured output."""
    try:
        graph = LangGraphGateway()
        output = graph.run(prompt=request.prompt)
    except ValueError as exc:  # pragma: no cover - defensive, not expected in stub
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc)) from exc

    return GatewayResponse(result=output)


@router.post(
    "/gateway/records",
    response_model=GatewayRecord,
    status_code=status.HTTP_201_CREATED,
)
def create_gateway_record(payload: GatewayCreate) -> GatewayRecord:
    """Persist a gateway prompt/response pair in the in-memory store."""

    record = GatewayRecord(id=uuid4(), **payload.model_dump())
    _records[record.id] = record
    return record


@router.get("/gateway/records", response_model=list[GatewayRecord])
def list_gateway_records() -> list[GatewayRecord]:
    """Return all stored gateway records."""

    return list(_records.values())


@router.get("/gateway/records/{record_id}", response_model=GatewayRecord)
def get_gateway_record(record_id: UUID) -> GatewayRecord:
    """Fetch a single gateway record by its identifier."""

    return _get_record_or_404(record_id)


@router.put("/gateway/records/{record_id}", response_model=GatewayRecord)
def update_gateway_record(record_id: UUID, payload: GatewayUpdate) -> GatewayRecord:
    """Update fields on an existing gateway record."""

    record = _get_record_or_404(record_id)
    updated_data = record.model_dump()
    updated_data.update(payload.model_dump(exclude_unset=True))
    updated_record = GatewayRecord(**updated_data)
    _records[record_id] = updated_record
    return updated_record


@router.delete("/gateway/records/{record_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_gateway_record(record_id: UUID) -> None:
    """Remove a gateway record from the in-memory store."""

    _get_record_or_404(record_id)
    del _records[record_id]
