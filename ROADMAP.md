# SOVEREIGN Roadmap

This is a living document. Community input shapes priorities — open a discussion to propose changes.

---

## ✅ v0.1.0 — Foundation (current)
- Five-agent pipeline with semantic routing
- FastAPI REST + WebSocket API
- ChromaDB memory with crystal extraction
- Docker, CI/CD, Prometheus metrics

---

## 🔨 v0.2.0 — Web Console
- React web dashboard with real-time agent streaming
- Session history browser
- Memory crystal viewer with semantic search
- Dark-theme mission control UI

---

## 🔌 v0.3.0 — Pluggable Agent Registry
- YAML-based agent configuration (no code changes to add a new agent)
- Agent marketplace: community-contributed agents installable via pip
- Per-query agent selection from the API
- Custom system prompt injection at runtime

---

## 👁️ v0.4.0 — Multi-Modal
- VISION agent: image analysis via LLaVA or Moondream
- FILE agent: ingest PDFs, code repos, markdown docs into memory
- Audio transcription pipeline (Whisper local)

---

## 🕸️ v0.5.0 — Agent Tool Use
- SENTINEL can call FORGE for code samples mid-analysis
- Agents can invoke external tools: web search, shell, file system
- MCP (Model Context Protocol) tool server support

---

## 🌐 v0.6.0 — Distributed Mode
- Multi-node agent swarm via Redis pub/sub
- Horizontal scaling: run multiple FORGE instances in parallel
- Kubernetes Helm chart

---

## 🏆 v1.0.0 — Production Ready
- Full stability guarantee, semantic versioning strictly enforced
- Zero-downtime rolling updates
- Admin UI for agent management
- Enterprise SSO support
- Official Docker Hub image + GitHub Container Registry
- PyPI package

---

## Ideas Under Consideration
*(Not yet scheduled — open a discussion to vote on these)*

- Fine-tuning pipeline: FORGE outputs become training data for domain-specific models
- DEBATE mode: two SENTINEL instances argue opposing views
- Time-based memory: crystals decay and are summarized over time
- Voice interface: Whisper in → TTS out for hands-free local AI
- IDE plugin (VS Code, JetBrains) using the WebSocket API

---

Have an idea? [Open a discussion →](https://github.com/yourusername/sovereign/discussions)
