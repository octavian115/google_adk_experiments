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

| # | Folder | What it covers | Key takeaway | Status |
|---|--------|----------------|--------------|--------|
| 01 | [exp01_basic_agent](exp01_basic_agent/) | Minimal `Agent` on a non-Gemini model via `LiteLlm` (GPT-4o-mini) | One `Agent` + `adk web` gives runner, sessions and a dev UI out of the box | Done |
| 02 | [exp02_google_agent](exp02_google_agent/) | Gemini agent with the built-in `google_search` tool | `google_search` only works with Gemini models | Built |
| 03 | [exp03_code_execution_agent](exp03_code_execution_agent/) | Gemini's built-in code execution via `code_executor` | Code execution is set on the agent itself, not passed in `tools` | Needs fix: import typo |
| 04 | [exp04_tavily_search_agent](exp04_tavily_search_agent/) | Third-party tool: Tavily search through `LangchainTool` | Existing LangChain tools can be wrapped and reused in ADK | Done |
| 05 | [exp05_world_clock_agent](exp05_world_clock_agent/) | Plain Python function as a tool | The type hints and docstring tell the model how to call the function | Done |
| 06 | [exp06_combined_tool_agent](exp06_combined_tool_agent/) | Function tool + Tavily + code execution in one agent | Built-in code execution can't be mixed with function tools, so it goes in a sub-agent wrapped with `AgentTool` | Done |
| 07 | [exp07_refund_agent](exp07_refund_agent/) | Course refund workflow: SQLite, `ToolContext` session state, user confirmation before saving | Enforce the policy in the tools, not just the prompt; `request_confirmation` puts the user in the loop | Done (prototype) |
| 08 | [exp08_github_and_filesystem_mcp_agent](exp08_github_and_filesystem_mcp_agent/) | Filesystem MCP (stdio) + read-only GitHub MCP (HTTP), on DeepSeek via Sarvam | Each `McpToolset` is one client to one server, with its own access limits | Done |
| 09 | [exp09_coding_agent](exp09_coding_agent/) | Coding agent: filesystem MCP + read-only GitHub MCP with `tool_filter` + a `run_shell` function tool | MCP and function tools work side by side; a command allowlist is a guardrail, not a sandbox | Done |
| 10 | [exp10_structured_output_agent](exp10_structured_output_agent/) | Extracting student enquiries into a Pydantic model with `output_schema` | Set `output_key` too: ADK then validates the result and saves it in session state | Done |
| P1 | project_job_hunt_agent | Mini project: job-hunt assistant combining the above | | Planned |

## Conventions

- Folder names must be valid Python identifiers (`exp01_...`, not `01_...`) so ADK can import them.
- Each experiment has its own `.env` (git-ignored) and a committed `.env.example`.
