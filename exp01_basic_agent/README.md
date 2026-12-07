# exp01: Basic agent

A minimal ADK `Agent` using OpenAI's `gpt-4o-mini` through `LiteLlm`, with `temperature=0.3` and `max_output_tokens=100`.

Run from the repo root: `uv run adk web`, then pick `exp01_basic_agent`.

**Learned:** ADK isn't Gemini-only; `LiteLlm` plugs in other providers. Sessions are stored locally in `.adk/session.db`.
