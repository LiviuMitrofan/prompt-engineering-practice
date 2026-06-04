# Prompt Engineering for AI-Integrated Apps — LangChain Demo

A small, runnable companion project for the workshop. Each script is self-contained,
heavily commented, and demonstrates one core idea. The same code runs against a
**frontier cloud model** (OpenAI or Anthropic) or a **locally hosted model** (Ollama)
by changing a single environment variable — this is the whole point: *good prompts and
good app structure are model-agnostic.*

## What's inside

| File | Idea it teaches |
|------|-----------------|
| `llm.py` | Model factory — swap frontier <-> local with one env var. The rest never changes. |
| `01_prompt_templates.py` | Prompts as code: parameterized templates, system vs user roles, delimiters. |
| `02_few_shot.py` | Few-shot prompting with a reusable example set. |
| `03_structured_output.py` | Force valid JSON with a schema (Pydantic) + output parser. |
| `04_prompt_injection.py` | Why you can't concatenate user input into instructions, and how to harden. |
| `05_eval.py` | Treat prompts like code: a golden set + automated regression check. |
| `evals/golden_set.json` | Tiny labelled dataset used by the eval script. |

## Setup

    python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
    pip install -r requirements.txt
    cp .env.example .env        # then edit .env

### Choosing a model — edit .env

    # Option A — frontier cloud
    LLM_PROVIDER=openai          # or: anthropic
    OPENAI_API_KEY=sk-...

    # Option B — local model via Ollama (no API key, offline)
    # LLM_PROVIDER=ollama
    # OLLAMA_MODEL=llama3.1

For the local route, install Ollama (https://ollama.com), then `ollama pull llama3.1`.

> No keys handy during the talk? Every script runs in `--demo` mode with a stubbed
> model so the code path is visible even offline:
> `python 01_prompt_templates.py --demo`

## Run

    python 01_prompt_templates.py
    python 02_few_shot.py
    python 03_structured_output.py
    python 04_prompt_injection.py
    python 05_eval.py

## The one takeaway

`llm.py` is the only file that knows *which* model you're using. Everything else —
templates, parsers, evals — is written against an abstract chat model. That separation
is what lets you move between a frontier model and a local one without rewriting your app.
