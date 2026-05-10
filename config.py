"""Application configuration — all settings via environment variables or .env file."""

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
    )

    # ── LLM Backend ────────────────────────────────────────────────────
    llm_base_url: str = Field(
        default="http://localhost:1234/v1",
        description="OpenAI-compatible base URL (LM Studio, Ollama, vLLM, OpenAI)",
    )
    llm_model: str = Field(
        default="local-model",
        description="Model identifier as shown in the backend",
    )
    llm_api_key: str = Field(
        default="lm-studio",
        description="API key — LM Studio and Ollama ignore this",
    )

    # ── Server ─────────────────────────────────────────────────────────
    host: str = "0.0.0.0"
    port: int = 8000
    log_level: str = "info"
    cors_origins: list[str] = ["*"]

    # ── Agents ─────────────────────────────────────────────────────────
    agent_max_tokens: int = 1000
    agent_temperature: float = 0.7
    agent_timeout_s: float = 60.0

    # ── Memory ─────────────────────────────────────────────────────────
    chroma_persist_dir: str = "./data/chroma"
    crystal_max_per_session: int = 3

    # ── Observability ──────────────────────────────────────────────────
    enable_metrics: bool = True
    metrics_port: int = 9090


settings = Settings()
