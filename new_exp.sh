#!/usr/bin/env bash
# Create a new ADK experiment folder without prompts or per-folder API keys.
# Usage: ./new_exp.sh exp03_tool_context [model]
# Keys come from the root .env (ADK searches parent folders for .env).
set -euo pipefail

name="${1:-}"
model="${2:-gemini-3.5-flash}"

if [[ -z "$name" ]]; then
  echo "Usage: ./new_exp.sh <folder_name> [model]   e.g. ./new_exp.sh exp03_tool_context"
  exit 1
fi
if [[ ! "$name" =~ ^[A-Za-z_][A-Za-z0-9_]*$ ]]; then
  echo "Error: '$name' must be a valid Python identifier (letters, digits, _; can't start with a digit)."
  exit 1
fi
if [[ -e "$name" ]]; then
  echo "Error: '$name' already exists."
  exit 1
fi

mkdir "$name"
echo "from . import agent as agent" > "$name/__init__.py"

cat > "$name/agent.py" <<PY
from google.adk.agents.llm_agent import Agent

root_agent = Agent(
    model='$model',
    name='root_agent',
    description='A helpful assistant for user questions.',
    instruction='Answer user questions to the best of your knowledge.',
    tools=[],
)
PY

cat > "$name/README.md" <<MD
# $name

**Goal:**

**Learned:**
MD

echo "Created $name/ (model: $model)"
echo "Next: edit $name/agent.py, then run: uv run adk web"
echo "Remember to add a row for $name to the experiment log in README.md"
