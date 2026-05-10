"""SOVEREIGN — Local Multi-Agent AI Orchestration Platform."""

from contextlib import asynccontextmanager

import structlog
import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from prometheus_client import make_asgi_app

from sovereign.api.routes import router
from sovereign.api.websocket import ws_router
from sovereign.config import settings
from sovereign.memory.store import MemoryStore

log = structlog.get_logger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Initialize and teardown application resources."""
    log.info("sovereign.boot", version="0.1.0", llm_base_url=settings.llm_base_url)
    app.state.memory = MemoryStore(persist_dir=settings.chroma_persist_dir)
    await app.state.memory.initialize()
    log.info("sovereign.ready", agents=5, memory="chromadb")
    yield
    log.info("sovereign.shutdown")


app = FastAPI(
    title="SOVEREIGN",
    description="Local multi-agent AI orchestration platform",
    version="0.1.0",
    docs_url="/docs",
    redoc_url="/redoc",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routers
app.include_router(router)
app.include_router(ws_router)

# Prometheus metrics endpoint
if settings.enable_metrics:
    metrics_app = make_asgi_app()
    app.mount("/metrics", metrics_app)


@app.get("/health", tags=["ops"])
async def health():
    return {"status": "ok", "version": "0.1.0"}


@app.get("/ready", tags=["ops"])
async def ready(request_app=None):
    return {"status": "ready", "agents": 5}


if __name__ == "__main__":
    uvicorn.run(
        "sovereign.main:app",
        host=settings.host,
        port=settings.port,
        log_level=settings.log_level,
        reload=False,
    )
