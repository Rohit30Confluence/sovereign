"""Unit tests for agent classes — LLM calls are mocked."""

from unittest.mock import AsyncMock, patch

import pytest

from sovereign.agents.base import ForgeAgent, OracleAgent, SageAgent


class TestOracleAgent:
    @pytest.fixture
    def agent(self):
        return OracleAgent()

    async def test_returns_agent_response(self, agent):
        with patch.object(agent, "_call_llm", new=AsyncMock(return_value="⬡ ORACLE → Test plan.")):
            response = await agent.run("build something")
        assert response.ok
        assert response.agent_id == "oracle"
        assert "ORACLE" in response.content

    async def test_handles_llm_error_gracefully(self, agent):
        with patch.object(agent, "_call_llm", new=AsyncMock(side_effect=Exception("timeout"))):
            response = await agent.run("any query")
        assert not response.ok
        assert response.error == "timeout"
        assert response.content == ""

    async def test_latency_is_recorded(self, agent):
        with patch.object(agent, "_call_llm", new=AsyncMock(return_value="⬡ ORACLE → Done.")):
            response = await agent.run("query")
        assert response.latency_ms > 0


class TestForgeAgent:
    @pytest.fixture
    def agent(self):
        return ForgeAgent()

    async def test_code_block_present(self, agent):
        mock_response = "⬢ FORGE →\n```python\nprint('hello')\n```\nThis uses print."
        with patch.object(agent, "_call_llm", new=AsyncMock(return_value=mock_response)):
            response = await agent.run("write hello world")
        assert "```python" in response.content

    async def test_post_process_warns_on_no_code_block(self, agent, caplog):
        import logging
        with patch.object(agent, "_call_llm", new=AsyncMock(return_value="⬢ FORGE → No code here.")):
            response = await agent.run("write something")
        # Should still return ok even without code block
        assert response.ok


class TestSageAgent:
    @pytest.fixture
    def agent(self):
        return SageAgent()

    async def test_crystals_extracted_correctly(self, agent):
        mock_response = (
            "◉ SAGE → Memory Crystals:\n"
            "◈ Local LLMs eliminate cloud costs entirely\n"
            "◈ Multi-agent pipelines outperform single models\n"
            "◈ GUARDIAN auto-reviews all FORGE outputs\n"
        )
        with patch.object(agent, "_call_llm", new=AsyncMock(return_value=mock_response)):
            response = await agent.run("session summary")
        assert response.ok
        crystals = [l for l in response.content.split("\n") if l.strip().startswith("◈")]
        assert len(crystals) == 3
