# Changelog

All notable changes to SOVEREIGN are documented here.

Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).
Versioning follows [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [Unreleased]

### Added
- Nothing yet — this is where your next contribution goes!

---

## [0.1.0] — 2026-05-10

### Added
- Five-agent pipeline: ORACLE, SENTINEL, FORGE, GUARDIAN, SAGE
- Semantic intent routing — queries auto-delegated based on NLP pattern matching
- ChromaDB persistent vector memory for cross-session crystal recall
- FastAPI REST API with `/query`, `/memory/crystals`, `/health`, `/ready`
- WebSocket endpoint `/ws/query` for real-time streaming responses
- Prometheus metrics: `sovereign_queries_total`, `sovereign_agent_latency_seconds`
- Docker + docker-compose with multi-stage production Dockerfile
- GitHub Actions CI: lint, type-check, test (Python 3.11 & 3.12), Docker build, security scan
- GUARDIAN auto-triggered after every FORGE response
- SAGE crystallizes 3 memory insights per session
- Full `.env`-based configuration via pydantic-settings
- Grafana dashboard JSON for observability stack
- MIT license, CONTRIBUTING guide, issue templates, PR template
- `pyproject.toml` with `ruff`, `mypy`, `pytest`, `bandit`, `safety`

[Unreleased]: https://github.com/yourusername/sovereign/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/yourusername/sovereign/releases/tag/v0.1.0
