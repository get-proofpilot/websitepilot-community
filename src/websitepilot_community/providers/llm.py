from __future__ import annotations


class LLMProvider:
    def complete(self, prompt: str) -> str:
        raise NotImplementedError


class MockLLMProvider(LLMProvider):
    def complete(self, prompt: str) -> str:
        return "Mock analysis generated from deterministic scoring. Connect an LLM provider for richer copy."
