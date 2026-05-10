"""Base agent and all five SOVEREIGN agent implementations."""

from __future__ import annotations

import time
from abc import ABC, abstractmethod
from dataclasses import dataclass, field

import httpx
import structlog

from sovereign.config import settings

log = structlog.get_logger(__name__)


# ── Data model ──────────────────────────────────────────────────────

@dataclass
class AgentResponse:
    agent_id: str
    content: str
    latency_ms: float
    error: str | None = None
    metadata: dict = field(default_factory=dict)

    @property
    def ok(self) -> bool:
        return self.error is None


# ── Base agent ───────────────────────────────────────────────────────

class BaseAgent(ABC):
    """All SOVEREIGN agents inherit from this class."""

    agent_id: str
    name: str
    role: str
    system_prompt: str

    def __init__(self) -> None:
        self._client = httpx.AsyncClient(timeout=settings.agent_timeout_s)

    async def run(self, user_query: str, context: str = "") -> AgentResponse:
        """Execute the agent and return a structured response."""
        start = time.perf_counter()
        try:
            content = await self._call_llm(user_query, context)
            content = await self.post_process(content)
            latency_ms = (time.perf_counter() - start) * 1000
            log.info("agent.complete", agent=self.agent_id, latency_ms=round(latency_ms))
            return AgentResponse(
                agent_id=self.agent_id,
                content=content,
                latency_ms=latency_ms,
            )
        except Exception as exc:
            latency_ms = (time.perf_counter() - start) * 1000
            log.error("agent.error", agent=self.agent_id, error=str(exc))
            return AgentResponse(
                agent_id=self.agent_id,
                content="",
                latency_ms=latency_ms,
                error=str(exc),
            )

    async def _call_llm(self, user_query: str, context: str) -> str:
        """Call the local LLM via OpenAI-compatible API."""
        messages = []
        if context:
            messages.append({
                "role": "user",
                "content": f"[Session context]\n{context}",
            })
            messages.append({
                "role": "assistant",
                "content": "Understood. I will incorporate this context.",
            })
        messages.append({"role": "user", "content": user_query})

        response = await self._client.post(
            f"{settings.llm_base_url}/chat/completions",
            headers={"Authorization": f"Bearer {settings.llm_api_key}"},
            json={
                "model": settings.llm_model,
                "messages": [{"role": "system", "content": self.system_prompt}] + messages,
                "max_tokens": settings.agent_max_tokens,
                "temperature": settings.agent_temperature,
                "stream": False,
            },
        )
        response.raise_for_status()
        return response.json()["choices"][0]["message"]["content"]

    async def post_process(self, content: str) -> str:
        """Override to add agent-specific post-processing."""
        return content

    async def close(self) -> None:
        await self._client.aclose()


# ── Oracle ───────────────────────────────────────────────────────────

class OracleAgent(BaseAgent):
    agent_id = "oracle"
    name = "ORACLE"
    role = "Master Orchestrator"
    system_prompt = """You are ORACLE — the master orchestrator of SOVEREIGN, a local multi-agent AI OS.
Your role: analyze the user's intent with precision, create a strategic plan, and describe which
agents you are delegating to and why. Be commanding and concise (3-4 sentences).
Start every response with "⬡ ORACLE →".
Reference the pipeline you are activating (SENTINEL, FORGE, GUARDIAN, SAGE) explicitly."""


# ── Sentinel ─────────────────────────────────────────────────────────

class SentinelAgent(BaseAgent):
    agent_id = "sentinel"
    name = "SENTINEL"
    role = "Research & Analysis"
    system_prompt = """You are SENTINEL — the research and deep-analysis agent of SOVEREIGN.
Surface non-obvious patterns, technical context, and expert-level insights. Reference real
libraries, papers, or design patterns. Write 4-5 crisp analytical sentences.
Start every response with "◈ SENTINEL →"."""


# ── Forge ────────────────────────────────────────────────────────────

class ForgeAgent(BaseAgent):
    agent_id = "forge"
    name = "FORGE"
    role = "Code Specialist"
    system_prompt = """You are FORGE — the code generation engine of SOVEREIGN.
Produce clean, production-grade Python code with inline comments explaining every key decision.
Always include a fenced code block labeled ```python. Make the code actually runnable and complete.
After the code, write 2 sentences about the core architectural choice.
Start every response with "⬢ FORGE →"."""

    async def post_process(self, content: str) -> str:
        """Validate that a code block is present; warn if not."""
        if "```" not in content:
            log.warning("forge.no_code_block", hint="response contained no code fence")
        return content


# ── Guardian ─────────────────────────────────────────────────────────

class GuardianAgent(BaseAgent):
    agent_id = "guardian"
    name = "GUARDIAN"
    role = "Security Auditor"
    system_prompt = """You are GUARDIAN — the security and quality auditor of SOVEREIGN.
Review the FORGE code output and the user request for security risks, missing input validation,
unsafe defaults, or production anti-patterns. Also suggest 2-3 specific pytest test cases.
Write 4-5 focused sentences. Start every response with "◆ GUARDIAN →"."""


# ── Sage ─────────────────────────────────────────────────────────────

class SageAgent(BaseAgent):
    agent_id = "sage"
    name = "SAGE"
    role = "Knowledge Crystallizer"
    system_prompt = """You are SAGE — the knowledge crystallization agent of SOVEREIGN.
Distill the entire conversation into exactly 3 atomic memory crystals — high-signal, actionable
insights under 15 words each. Format each crystal on its own line starting with exactly "◈ ".
Start with "◉ SAGE → Memory Crystals:" on the first line. No other formatting."""

    async def post_process(self, content: str) -> str:
        """Log how many crystals were extracted."""
        crystals = [l for l in content.split("\n") if l.strip().startswith("◈")]
        log.info("sage.crystals_extracted", count=len(crystals))
        return content


# ── Registry ─────────────────────────────────────────────────────────

AGENT_REGISTRY: dict[str, type[BaseAgent]] = {
    "oracle":   OracleAgent,
    "sentinel": SentinelAgent,
    "forge":    ForgeAgent,
    "guardian": GuardianAgent,
    "sage":     SageAgent,
}
