"""Unit tests for the pipeline router — no LLM calls."""

import pytest
from sovereign.core.pipeline import PipelineRouter


@pytest.fixture
def router():
    return PipelineRouter()


class TestPipelineRouter:
    def test_oracle_and_sage_always_run(self, router):
        pipeline = router.route("hello world")
        assert "oracle" in pipeline
        assert "sage" in pipeline

    def test_code_query_activates_forge_and_guardian(self, router):
        pipeline = router.route("write a FastAPI server")
        assert "forge" in pipeline
        assert "guardian" in pipeline

    def test_guardian_always_follows_forge(self, router):
        pipeline = router.route("build a Python agent")
        forge_idx = pipeline.index("forge")
        guardian_idx = pipeline.index("guardian")
        assert guardian_idx > forge_idx

    def test_research_query_activates_sentinel(self, router):
        pipeline = router.route("explain how multi-agent systems work")
        assert "sentinel" in pipeline

    def test_no_duplicates_in_pipeline(self, router):
        pipeline = router.route("explain and build a local AI agent")
        assert len(pipeline) == len(set(pipeline))

    def test_sage_is_last(self, router):
        pipeline = router.route("write and explain a FastAPI endpoint")
        assert pipeline[-1] == "sage"

    def test_override_respected(self, router):
        override = ["oracle", "forge", "sage"]
        pipeline = router.route("some query", override=override)
        assert pipeline == override

    def test_simple_greeting_minimal_pipeline(self, router):
        pipeline = router.route("hi")
        # Should only have oracle + sage for a plain greeting
        assert "forge" not in pipeline
        assert "guardian" not in pipeline

    @pytest.mark.parametrize("query,expected_agent", [
        ("build an api server", "forge"),
        ("implement a class", "forge"),
        ("explain neural networks", "sentinel"),
        ("what is lm studio", "sentinel"),
        ("how does ollama work", "sentinel"),
        ("write a script for data processing", "forge"),
    ])
    def test_routing_parametrized(self, router, query, expected_agent):
        pipeline = router.route(query)
        assert expected_agent in pipeline
