# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Setup

```powershell
python -m venv .venv && .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env   # then fill in API keys
```

## Running scripts

Each numbered script is standalone — run any one directly:

```powershell
python 01_prompt_templates.py
python 02_few_shot.py
python 03_structured_output.py
python 04_prompt_injection.py
python 05_eval.py
```

Every script accepts `--demo` to run with a stubbed model (no API key, no network):

```powershell
python 01_prompt_templates.py --demo
```

The eval script (`05_eval.py`) asserts accuracy ≥ 75% and will exit non-zero on regression when not in `--demo` mode.

## Architecture

`llm.py` is the **single model-selection boundary**. It exports `get_chat_model()` which returns a LangChain chat model based on `LLM_PROVIDER` in `.env`. The three supported providers are `openai`, `anthropic`, and `ollama`. All other files import only from `llm.py` — they never reference a provider directly.

The chain pattern used throughout is LangChain's pipe syntax: `prompt | model` (or `prompt | model | parser`). Scripts build a `ChatPromptTemplate`, pipe it through the model, and optionally pipe through an output parser.

`evals/golden_set.json` is the labelled dataset for `05_eval.py`. Add cases there when extending the eval coverage.

## Model configuration (`.env`)

| Variable | Default | Purpose |
|---|---|---|
| `AZURE_AI_FOUNDRY_ENDPOINT` | — | Azure AI Foundry OpenAI-compatible endpoint URL |
| `AZURE_AI_FOUNDRY_TOKEN` | — | API token for the deployment |
| `AZURE_OPENAI_MODEL` | `gpt-5.4` | Model/deployment name |
| `AZURE_OPENAI_API_VERSION` | `2025-04-01-preview` | API version |
| `AZURE_OPENAI_REASONING_EFFORT` | `medium` | Reasoning effort: `low` / `medium` / `high` |
