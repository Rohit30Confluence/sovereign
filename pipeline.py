"""Pipeline router — semantic intent detection and agent execution."""

from __future__ import annotations

import asyncio
import re
import time
from dataclasses import dataclass, field

import structlog
from prometheus_client import Counter, Histogram

from sovereign.agents.base import AGENT_REGISTRY, AgentResponse, BaseAgent

log = structlog.get_logger(__name__)

# ── Prometheus metrics ────────────────────────────────────────────────

QUERIES_TOTAL = Counter("sovereign_queries_total", "Total queries processed")
AGENT_LATENCY = Histogram(
    "sovereign_agent_latency_seconds",
    "Per-agent latency",
    ["agent"],
)
PIPELINE_ERRORS = Counter(
    "sovereign_pipeline_errors_total",
    "Pipeline execution errors",
    ["agent"],
)

# ── Routing rules ─────────────────────────────────────────────────────

_ROUTING_RULES: dict[str, re.Pattern] = {
    "sentinel": re.compile(
        r"\b(explain|research|what|how|why|analyze|compare|difference|"
        r"understand|concept|architecture|theory|history|mechanism)\b",
        re.IGNORECASE,
    ),
    "forge": re.compile(
        r"\b(code|build|implement|write|function|class|script|api|server|"
        r"agent|lm.?studio|ollama|fastapi|flask|aiohttp|async|endpoint|route|tool)\b",
        re.IGNORECASE,
    ),
}

# GUARDIAN always follows FORGE; ORACLE and SAGE always run.
_ALWAYS_FIRST = ["oracle"]
_ALWAYS_LAST = ["sage"]
_FORGE_REQUIRES_GUARDIAN = True


# ── Pipeline result ───────────────────────────────────────────────────

@dataclass
class PipelineResult:
    session_id: str
    query: str
    pipeline_used: list[str]
    responses: dict[str, AgentResponse]
    crystals: list[str]
    total_latency_ms: float
    errors: list[str] = field(default_factory=list)

    @property
    def ok(self) -> bool:
        return len(self.errors) == 0


# ── Router ────────────────────────────────────────────────────────────

class PipelineRouter:
    """Determines which agents to activate based on query semantics."""

    def route(self, query: str, override: list[str] | None = None) -> list[str]:
        if override:
            return override

        pipeline: list[str] = list(_ALWAYS_FIRST)

        for agent_id, pattern in _ROUTING_RULES.items():
            if pattern.search(query):
                pipeline.append(agent_id)

        # GUARDIAN always follows FORGE
        if "forge" in pipeline and _FORGE_REQUIRES_GUARDIAN:
            pipeline.append("guardian")

        # De-duplicate while preserving order, then append always-last
        seen: set[str] = set()
        ordered: list[str] = []
        for a in pipeline:
            if a not in seen:
                seen.add(a)
                ordered.append(a)

        for a in _ALWAYS_LAST:
            if a not in seen:
                ordered.append(a)

        return ordered


# ── Executor ─────────────────────────────────────────────────────────

class PipelineExecutor:
    """Executes the agent pipeline sequentially with context propagation."""

    def __init__(self) -> None:
        self._router = PipelineRouter()
        self._agents: dict[str, BaseAgent] = {
            k: cls() for k, cls in AGENT_REGISTRY.items()
        }

    async def run(
        self,
        query: str,
        session_id: str,
        context: str = "",
        pipeline_override: list[str] | None = None,
    ) -> PipelineResult:
        QUERIES_TOTAL.inc()
        start = time.perf_counter()

        pipeline = self._router.route(query, pipeline_override)
        log.info("pipeline.start", session=session_id, agents=pipeline, query=query[:80])

        responses: dict[str, AgentResponse] = {}
        errors: list[str] = []
        running_context = context

        for agent_id in pipeline:
            agent = self._agents.get(agent_id)
            if agent is None:
                log.warning("pipeline.unknown_agent", agent_id=agent_id)
                continue

            log.info("pipeline.agent_start", agent=agent_id, session=session_id)
            response = await agent.run(query, running_context)
            responses[agent_id] = response

            if response.ok:
                # Append this agent's output to context for the next agent
                running_context += f"\n{agent.name}: {response.content}"
                AGENT_LATENCY.labels(agent=agent_id).observe(response.latency_ms / 1000)
            else:
                errors.append(f"{agent_id}: {response.error}")
                PIPELINE_ERRORS.labels(agent=agent_id).inc()
                log.error("pipeline.agent_error", agent=agent_id, error=response.error)

        # Extract SAGE memory crystals
        crystals: list[str] = []
        if "sage" in responses and responses["sage"].ok:
            crystals = [
                line.replace("◈", "").strip()
                for line in responses["sage"].content.split("\n")
                if line.strip().startswith("◈")
            ]

        total_latency_ms = (time.perf_counter() - start) * 1000
        log.info(
            "pipeline.complete",
            session=session_id,
            total_ms=round(total_latency_ms),
            crystals=len(crystals),
            errors=len(errors),
        )

        return PipelineResult(
            session_id=session_id,
            query=query,
            pipeline_used=pipeline,
            responses=responses,
            crystals=crystals,
            total_latency_ms=total_latency_ms,
            errors=errors,
        )

    async def close(self) -> None:
        await asyncio.gather(*(a.close() for a in self._agents.values()))
