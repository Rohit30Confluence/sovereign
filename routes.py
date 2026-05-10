"""FastAPI route handlers for the SOVEREIGN API."""

from __future__ import annotations

import uuid

from fastapi import APIRouter, Depends, HTTPException, Request
from pydantic import BaseModel, Field

from sovereign.core.pipeline import PipelineExecutor, PipelineResult

router = APIRouter(prefix="/api/v1", tags=["sovereign"])

# ── Request / Response schemas ────────────────────────────────────────

class QueryRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=4000, description="User query")
    session_id: str | None = Field(default=None, description="Optional session ID for context continuity")
    pipeline_override: list[str] | None = Field(default=None, description="Override which agents run")


class AgentResponseSchema(BaseModel):
    content: str
    latency_ms: float
    error: str | None = None


class QueryResponse(BaseModel):
    session_id: str
    pipeline_used: list[str]
    responses: dict[str, AgentResponseSchema]
    crystals: list[str]
    total_latency_ms: float
    ok: bool


class CrystalSearchRequest(BaseModel):
    query: str
    limit: int = Field(default=10, ge=1, le=100)


# ── Dependency ────────────────────────────────────────────────────────

def get_executor(request: Request) -> PipelineExecutor:
    if not hasattr(request.app.state, "executor"):
        request.app.state.executor = PipelineExecutor()
    return request.app.state.executor


# ── Routes ────────────────────────────────────────────────────────────

@router.post("/query", response_model=QueryResponse, summary="Submit a query to the agent pipeline")
async def query(
    body: QueryRequest,
    executor: PipelineExecutor = Depends(get_executor),
):
    session_id = body.session_id or str(uuid.uuid4())

    result: PipelineResult = await executor.run(
        query=body.text,
        session_id=session_id,
        pipeline_override=body.pipeline_override,
    )

    return QueryResponse(
        session_id=session_id,
        pipeline_used=result.pipeline_used,
        responses={
            agent_id: AgentResponseSchema(
                content=r.content,
                latency_ms=r.latency_ms,
                error=r.error,
            )
            for agent_id, r in result.responses.items()
        },
        crystals=result.crystals,
        total_latency_ms=result.total_latency_ms,
        ok=result.ok,
    )


@router.get("/memory/crystals", summary="Retrieve stored memory crystals")
async def get_crystals(request: Request, limit: int = 20):
    memory = getattr(request.app.state, "memory", None)
    if memory is None:
        raise HTTPException(status_code=503, detail="Memory store not initialized")
    crystals = await memory.get_recent(limit=limit)
    return {"crystals": crystals, "count": len(crystals)}


@router.post("/memory/search", summary="Semantic search over memory crystals")
async def search_crystals(body: CrystalSearchRequest, request: Request):
    memory = getattr(request.app.state, "memory", None)
    if memory is None:
        raise HTTPException(status_code=503, detail="Memory store not initialized")
    results = await memory.search(query=body.query, limit=body.limit)
    return {"results": results, "query": body.query}


@router.delete("/memory/crystals", summary="Clear all stored crystals")
async def clear_crystals(request: Request):
    memory = getattr(request.app.state, "memory", None)
    if memory is None:
        raise HTTPException(status_code=503, detail="Memory store not initialized")
    await memory.clear()
    return {"status": "cleared"}
