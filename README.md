# Google ADK Experiments

My hands-on log while learning [Google Agent Development Kit (ADK)](https://google.github.io/adk-docs/) in Python.
Each folder is one self-contained experiment. Coming from LangChain/LangGraph, I'm noting how ADK's concepts map across.

## Setup

```bash
uv sync                      # install dependencies
cp exp01_basic_agent/.env.example exp01_basic_agent/.env   # then add your keys
uv run adk web               # run from the repo root: every exp folder shows up as an agent
```

## Experiment log

| # | Folder | What it covers | Key takeaway |
|---|--------|----------------|--------------|
| 01 | [exp01_basic_agent](exp01_basic_agent/) | Minimal `Agent`, non-Gemini model via `LiteLlm` (GPT-4o-mini), `GenerateContentConfig` | One `Agent` + `adk web` gives runner, sessions and a dev UI out of the box |
| 02 | exp02_function_tools | Plain Python functions as tools | _planned_ |
| 03 | exp03_tool_context_state | `ToolContext` and session state | _planned_ |
| 04 | exp04_agent_as_tool | `AgentTool`, built-in `google_search` (Gemini only) | _planned_ |
| 09 | [exp09_coding_agent](exp09_coding_agent/) | Coding agent: filesystem MCP + read-only GitHub MCP with `tool_filter` + a `run_shell` function tool | _in progress_ |
| P1 | project_job_hunt_agent | Mini project: job-hunt assistant combining the above | _planned_ |

## Conventions

- Folder names must be valid Python identifiers (`exp01_...`, not `01_...`) so ADK can import them.
- Each experiment has its own `.env` (git-ignored) and a committed `.env.example`.
