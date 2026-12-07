# Commands cheat sheet

Run everything from the repo root: `~/Documents/google-adk-experiments`

## New experiment

```bash
./new_exp.sh exp03_tool_context                 # Gemini (gemini-3.5-flash) by default
./new_exp.sh exp04_gpt_agent openai/gpt-4o-mini # any model string
```
For non-Gemini models, wrap the model in `LiteLlm(model='...')` inside `agent.py`.
Folder names must be valid Python identifiers: `exp03_x` works, `03_x` doesn't.

## Run agents

```bash
uv run adk web                      # browser UI, lists every experiment folder
uv run adk run exp02_google_agent   # chat in the terminal
```

## Dependencies

```bash
uv sync               # install from pyproject/uv.lock
uv add <package>      # add a new dependency
```

## API keys

One `.env` in the repo root (git-ignored), used by every experiment:
```
GOOGLE_GENAI_USE_ENTERPRISE=0
GOOGLE_API_KEY=...
OPENAI_API_KEY=...
```
Don't create `.env` files inside experiment folders: a folder's own `.env` wins over the root one.

## Git

```bash
git status                          # what changed
git add -A && git commit -m "exp03: tool context state"
git log --oneline                   # history
git push                            # once a GitHub remote is set up
```

First-time GitHub setup (create an empty repo on github.com with no README first):
```bash
git remote add origin https://github.com/<you>/google-adk-experiments.git
git push -u origin main
```

## Imports you'll keep using

```python
from google.adk.agents.llm_agent import Agent
from google.adk.models.lite_llm import LiteLlm   # non-Gemini models
from google.adk.tools import google_search       # Gemini models only
from google.adk.tools.tool_context import ToolContext
from google.adk.tools.agent_tool import AgentTool
from google.genai import types                   # GenerateContentConfig etc.
```
