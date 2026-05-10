<div align="center">

```
 ██████╗ ██████╗ ██╗   ██╗███████╗██████╗ ███████╗██╗ ██████╗ ███╗   ██╗
██╔════╝██╔═══██╗██║   ██║██╔════╝██╔══██╗██╔════╝██║██╔════╝ ████╗  ██║
╚█████╗ ██║   ██║╚██╗ ██╔╝█████╗  ██████╔╝█████╗  ██║██║  ███╗██╔██╗ ██║
 ╚═══██╗██║   ██║ ╚████╔╝ ██╔══╝  ██╔══██╗██╔══╝  ██║██║   ██║██║╚██╗██║
██████╔╝╚██████╔╝  ╚██╔╝  ███████╗██║  ██║███████╗██║╚██████╔╝██║ ╚████║
╚═════╝  ╚═════╝    ╚═╝   ╚══════╝╚═╝  ╚═╝╚══════╝╚═╝ ╚═════╝ ╚═╝  ╚═══╝
```

**Local Multi-Agent AI Orchestration Platform**

*Privacy-sovereign · Zero cloud dependency · $0/query · Production-grade*

[![CI](https://github.com/yourusername/sovereign/actions/workflows/ci.yml/badge.svg)](https://github.com/yourusername/sovereign/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-10B981.svg)](https://opensource.org/licenses/MIT)
[![Python 3.11+](https://img.shields.io/badge/python-3.11+-38BDF8.svg)](https://www.python.org/)
[![Docker](https://img.shields.io/badge/docker-ready-A855F7.svg)](https://hub.docker.com/)
[![LM Studio](https://img.shields.io/badge/LM%20Studio-compatible-F97316.svg)](https://lmstudio.ai/)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-F59E0B.svg)](CONTRIBUTING.md)

[**Quick Start**](#-quick-start) · [**Architecture**](#-architecture) · [**Agents**](#-the-five-agents) · [**API Docs**](#-api-reference) · [**Contributing**](#-contributing) · [**Roadmap**](#-roadmap)

</div>

---

## What is SOVEREIGN?

SOVEREIGN is an open-source **local multi-agent AI orchestration platform** that runs five specialized AI agents entirely on your own hardware — no cloud, no subscriptions, no data leaving your machine.

Inspired by the [Indently LM Studio Python agent series](https://www.youtube.com/watch?v=LykXu60aKoY), SOVEREIGN takes the concept of a single local AI agent and scales it into a full cognitive pipeline: five agents with distinct roles, semantic routing, persistent memory crystallization, and automatic security auditing — all served through a production-ready FastAPI backend.

```
User Query → ORACLE (orchestrates) → SENTINEL (research) → FORGE (code)
                                    ↘ GUARDIAN (security audit of FORGE output)
                                    → SAGE (crystallizes 3 memory insights)
```

---

## ✨ Features

| Feature | Description |
|---|---|
| 🔒 **Privacy Sovereign** | Zero bytes leave your machine. Built for HIPAA, GDPR, and air-gapped environments |
| ⚡ **Zero-Cost Inference** | Replaces per-token cloud billing with one-time hardware. Infinite throughput |
| 🧠 **5-Agent Pipeline** | Specialized cognitive roles: Orchestrator, Researcher, Code Forge, Security Auditor, Memory |
| ◉ **Crystallizing Memory** | SAGE distills 3 atomic insights per session into a persistent vector store |
| 🔄 **Semantic Routing** | Queries are auto-routed to relevant agents based on NLP intent detection |
| 🛡️ **Auto Security Audit** | GUARDIAN reviews every FORGE output automatically — no manual review needed |
| 🏭 **Production-Native** | FastAPI + Docker + Prometheus metrics + structured logging out of the box |
| 🔌 **LM Studio / Ollama** | OpenAI-compatible API — swap local ↔ cloud with one env var |

---

## 🚀 Quick Start

### Prerequisites

- Python 3.11+
- [LM Studio](https://lmstudio.ai/) or [Ollama](https://ollama.ai/) running locally
- Docker (optional but recommended)

### Option A — Docker (Recommended)

```bash
git clone https://github.com/yourusername/sovereign.git
cd sovereign
cp .env.example .env          # edit LLM_BASE_URL if needed
docker compose up --build
```

Open `http://localhost:8000/docs` for the interactive API.

### Option B — Local Python

```bash
git clone https://github.com/yourusername/sovereign.git
cd sovereign

python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -e ".[dev]"

cp .env.example .env           # set LLM_BASE_URL=http://localhost:1234/v1
sovereign serve                # starts FastAPI on :8000
```

### Option C — One-liner (curl)

```bash
curl -fsSL https://raw.githubusercontent.com/yourusername/sovereign/main/scripts/install.sh | bash
```

### First Query

```bash
curl -X POST http://localhost:8000/query \
  -H "Content-Type: application/json" \
  -d '{"text": "Build a local AI agent in Python with LM Studio"}'
```

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                        SOVEREIGN OS v1.0                        │
│                                                                 │
│   User Request                                                  │
│        │                                                        │
│        ▼                                                        │
│   ┌─────────────────────────────────────────────────┐          │
│   │          ⬡  ORACLE  (Master Orchestrator)        │          │
│   │    intent analysis · pipeline planning · routing │          │
│   └───────────┬──────────────────────┬──────────────┘          │
│               │                      │                          │
│        ┌──────┴──────┐        ┌──────┴───────┐                 │
│        ▼             ▼        ▼              ▼                  │
│   ┌─────────┐  ┌─────────┐  ┌──────────┐  ┌──────────┐        │
│   │◈SENTINEL│  │ ⬢ FORGE │→ │◆GUARDIAN │  │(parallel)│        │
│   │Research │  │  Code   │  │ Security │  │          │        │
│   │Analysis │  │ Specialist│ │ Auditor  │  │          │        │
│   └────┬────┘  └────┬────┘  └────┬─────┘  └──────────┘        │
│        │            │            │                              │
│        └────────────┼────────────┘                             │
│                     ▼                                           │
│              ┌──────────────┐                                   │
│              │  ◉  SAGE     │                                   │
│              │  Knowledge   │                                   │
│              │ Crystallizer │                                   │
│              └──────┬───────┘                                   │
│                     │                                           │
│                     ▼                                           │
│            ┌─────────────────┐                                  │
│            │  ChromaDB       │  ← persistent vector memory      │
│            │  Vector Store   │                                  │
│            └─────────────────┘                                  │
│                                                                 │
│   FastAPI :8000  │  Prometheus :9090  │  LM Studio :1234        │
└─────────────────────────────────────────────────────────────────┘
```

### Component Stack

```
sovereign/
├── api/            FastAPI routers, WebSocket streaming, middleware
├── agents/         Agent classes (Oracle, Sentinel, Forge, Guardian, Sage)
├── core/           Pipeline router, context manager, base agent
├── memory/         ChromaDB vector store, crystal extractor
├── models/         Pydantic v2 schemas for all I/O
└── config.py       Settings via pydantic-settings + .env
```

---

## 🤖 The Five Agents

### ⬡ ORACLE — Master Orchestrator
- Analyzes user intent and builds the execution pipeline
- Determines which agents to activate based on semantic routing rules
- Aggregates context across all agent responses
- **Always active** on every query

### ◈ SENTINEL — Research & Analysis
- Deep-scans topics for non-obvious patterns and expert context
- References real libraries, design patterns, and papers
- **Triggered by**: `explain`, `research`, `what`, `how`, `why`, `compare`

### ⬢ FORGE — Code Specialist
- Produces clean, production-grade Python with inline comments
- Generates runnable, complete code — never skeleton stubs
- **Triggered by**: `code`, `build`, `write`, `implement`, `api`, `server`

### ◆ GUARDIAN — Security Auditor
- Automatically reviews every FORGE output for vulnerabilities
- Flags missing validation, unsafe defaults, production anti-patterns
- Suggests specific `pytest` test cases
- **Always triggered after FORGE**

### ◉ SAGE — Knowledge Crystallizer
- Distills the entire session into exactly 3 atomic memory crystals
- Stores crystals in ChromaDB for cross-session recall
- **Always active**, runs last in every pipeline

---

## 📡 API Reference

Full interactive docs at `http://localhost:8000/docs`

### POST `/query`
Submit a query to the agent pipeline.

```json
// Request
{
  "text": "Build a FastAPI endpoint that wraps local LLM inference",
  "session_id": "optional-uuid",
  "pipeline_override": ["oracle", "forge", "guardian", "sage"]
}

// Response
{
  "session_id": "uuid",
  "pipeline_used": ["oracle", "forge", "guardian", "sage"],
  "responses": {
    "oracle":   { "content": "...", "latency_ms": 312 },
    "forge":    { "content": "...", "latency_ms": 841 },
    "guardian": { "content": "...", "latency_ms": 445 },
    "sage":     { "content": "...", "latency_ms": 298 }
  },
  "crystals": ["insight one", "insight two", "insight three"],
  "total_latency_ms": 1896
}
```

### GET `/memory/crystals`
Retrieve stored memory crystals with optional semantic search.

```bash
GET /memory/crystals?query=local+LLM+architecture&limit=10
```

### GET `/health` · `/ready` · `/metrics`
Standard production health and Prometheus metrics endpoints.

### WebSocket `/ws/query`
Streaming responses — each agent's output streams in real-time as it completes.

---

## ⚙️ Configuration

Copy `.env.example` to `.env` and configure:

```env
# LLM Backend (LM Studio, Ollama, or any OpenAI-compatible endpoint)
LLM_BASE_URL=http://localhost:1234/v1
LLM_MODEL=lmstudio-community/Meta-Llama-3.1-8B-Instruct-GGUF
LLM_API_KEY=lm-studio                    # LM Studio ignores this

# Server
HOST=0.0.0.0
PORT=8000
LOG_LEVEL=info

# Memory
CHROMA_PERSIST_DIR=./data/chroma
CRYSTAL_MAX_PER_SESSION=3

# Agents
AGENT_MAX_TOKENS=1000
AGENT_TEMPERATURE=0.7
ORACLE_ALWAYS_ACTIVE=true
SAGE_ALWAYS_ACTIVE=true

# Observability
ENABLE_METRICS=true
METRICS_PORT=9090
```

---

## 🏃 Running with Different Backends

SOVEREIGN works with any OpenAI-compatible local inference server:

```bash
# LM Studio (default)
LLM_BASE_URL=http://localhost:1234/v1

# Ollama
LLM_BASE_URL=http://localhost:11434/v1
LLM_MODEL=llama3.1:8b

# vLLM (production GPU server)
LLM_BASE_URL=http://your-gpu-server:8000/v1
LLM_MODEL=meta-llama/Meta-Llama-3.1-8B-Instruct

# Cloud fallback (OpenAI)
LLM_BASE_URL=https://api.openai.com/v1
LLM_API_KEY=sk-...
LLM_MODEL=gpt-4o-mini
```

---

## 📊 Observability

SOVEREIGN ships with full observability out of the box:

```
Prometheus metrics → http://localhost:9090/metrics
  sovereign_queries_total
  sovereign_agent_latency_seconds{agent="forge"}
  sovereign_crystals_total
  sovereign_pipeline_errors_total

Structured JSON logs → stdout (pipe to Loki, Datadog, etc.)
```

Import the included `docs/grafana-dashboard.json` for a pre-built Grafana dashboard.

---

## 🧪 Testing

```bash
# Unit tests
pytest tests/unit -v

# Integration tests (requires LM Studio running)
pytest tests/integration -v --lm-studio

# All tests with coverage
pytest --cov=sovereign --cov-report=html

# Type checking
mypy sovereign/

# Linting
ruff check sovereign/
```

---

## 🤝 Contributing

We welcome contributions of all kinds. SOVEREIGN is built by the community, for the community.

**Quick contribution guide:**

1. Fork the repo
2. Create a branch: `git checkout -b feat/your-feature`
3. Make your changes and add tests
4. Run `pytest && ruff check sovereign/`
5. Open a PR — use the template provided

Please read [CONTRIBUTING.md](.github/CONTRIBUTING.md) for full guidelines, and [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) for community standards.

**Good first issues** are tagged [`good first issue`](https://github.com/yourusername/sovereign/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22) — perfect if you're new to the project.

---

## 🗺️ Roadmap

See [ROADMAP.md](ROADMAP.md) for the full plan. Highlights:

- [ ] **v0.2** — Web UI dashboard (React + WebSocket streaming)
- [ ] **v0.3** — Pluggable agent registry (add your own agents via config)
- [ ] **v0.4** — Multi-modal support (vision agents for image analysis)
- [ ] **v0.5** — Agent-to-agent tool calling (SENTINEL can query FORGE)
- [ ] **v1.0** — Fully distributed multi-node agent swarm

---

## 📚 Inspiration & Resources

- [Indently — Build a Local AI Agent in Python](https://www.youtube.com/watch?v=LykXu60aKoY) — the seed idea
- [LM Studio Docs](https://lmstudio.ai/docs/developer)
- [LangChain LCEL](https://python.langchain.com/docs/expression_language/)
- [ChromaDB](https://docs.trychroma.com/)

---

## 📄 License

MIT — free for personal and commercial use. See [LICENSE](LICENSE).

---

<div align="center">

Built with 🧠 by the open-source community · **Star ⭐ if SOVEREIGN saves you a cloud bill**

</div>
# sovereign
