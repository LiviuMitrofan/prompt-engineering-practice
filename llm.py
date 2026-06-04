"""
llm.py — the ONLY file that knows which model we're talking to.

Uses Azure AI Foundry with OpenAI-compatible models via langchain-openai.
Configure via .env:  AZURE_AI_FOUNDRY_ENDPOINT, AZURE_AI_FOUNDRY_TOKEN,
                     AZURE_OPENAI_MODEL, AZURE_OPENAI_API_VERSION,
                     AZURE_OPENAI_REASONING_EFFORT.
"""
from __future__ import annotations
import os
import sys
from dotenv import load_dotenv

load_dotenv()

# ---- A tiny offline stub so the demos run with no keys / no network ---------
from langchain_core.runnables import Runnable


class _StubChatModel(Runnable):
    """A no-LLM stand-in that behaves like a LangChain chat model, so the whole
    chain (`prompt | model`) runs with no API key and no network. Enable with --demo."""
    def __init__(self, canned="other"):
        self._canned = canned

    def invoke(self, input, config=None, **kwargs):
        from langchain_core.messages import AIMessage
        return AIMessage(content=self._canned)

    def with_structured_output(self, schema):
        class _Structured(Runnable):
            def invoke(_self, input, config=None, **kwargs):
                return schema()
        return _Structured()


def get_chat_model(effort: str | None = None, demo: bool | None = None):
    """Return an Azure AI Foundry chat model (or a stub in --demo mode).

    effort: "low" | "medium" | "high" — overrides AZURE_OPENAI_REASONING_EFFORT.
    """
    demo = demo if demo is not None else ("--demo" in sys.argv)
    if demo:
        return _StubChatModel()

    from langchain_openai import AzureChatOpenAI

    reasoning_effort = effort or os.getenv("AZURE_OPENAI_REASONING_EFFORT", "low")

    return AzureChatOpenAI(
        azure_endpoint=os.environ["AZURE_AI_FOUNDRY_ENDPOINT"],
        azure_deployment=os.getenv("AZURE_OPENAI_MODEL", "gpt-5.4"),
        api_key=os.environ["AZURE_AI_FOUNDRY_TOKEN"],
        api_version=os.getenv("AZURE_OPENAI_API_VERSION", "2025-04-01-preview"),
        reasoning_effort=reasoning_effort,
    )


def banner(title: str) -> None:
    print("\n" + "=" * 70 + f"\n{title}\n" + "=" * 70)
