# ── Stage 1: Builder ────────────────────────────────────────────────
FROM python:3.11-slim AS builder

WORKDIR /build

RUN pip install --no-cache-dir hatchling

COPY pyproject.toml README.md ./
COPY sovereign/ sovereign/

RUN pip install --no-cache-dir --prefix=/install .

# ── Stage 2: Runtime ────────────────────────────────────────────────
FROM python:3.11-slim AS runtime

LABEL org.opencontainers.image.title="SOVEREIGN"
LABEL org.opencontainers.image.description="Local multi-agent AI orchestration platform"
LABEL org.opencontainers.image.source="https://github.com/yourusername/sovereign"
LABEL org.opencontainers.image.licenses="MIT"

# Security: run as non-root
RUN groupadd -r sovereign && useradd -r -g sovereign sovereign

WORKDIR /app

# Copy installed packages from builder
COPY --from=builder /install /usr/local

# Copy application
COPY --from=builder /build/sovereign ./sovereign/

# Data directory for ChromaDB
RUN mkdir -p /app/data/chroma && chown -R sovereign:sovereign /app/data

USER sovereign

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=15s --retries=3 \
    CMD python -c "import httpx; httpx.get('http://localhost:8000/health').raise_for_status()"

EXPOSE 8000 9090

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    HOST=0.0.0.0 \
    PORT=8000

CMD ["python", "-m", "sovereign.main"]
