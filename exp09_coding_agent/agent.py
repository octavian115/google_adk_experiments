import os
import shlex
import subprocess
from pathlib import Path
from dotenv import load_dotenv

from google.adk.agents.llm_agent import Agent
from google.adk.models.lite_llm import LiteLlm
from google.adk.tools.mcp_tool import McpToolset, StdioConnectionParams, StreamableHTTPConnectionParams
from mcp import StdioServerParameters

load_dotenv()

github_token = os.getenv("GITHUB_TOKEN")
if not github_token:
    raise ValueError("GITHUB_TOKEN not found in environment variables. Please set it in your .env file.")

# The one folder the agent may read, write and run commands in.
folder = (Path(__file__).parent / "workspace").resolve()
folder.mkdir(exist_ok=True)
WORKSPACE = str(folder)

# Same Sarvam setup as exp08 (OpenAI-compatible endpoint through LiteLlm).
sarvam_model = LiteLlm(
    model="openai/deepseekv4.1-flash-1017",
    api_base="https://api.sarvam.ai/v2",
    api_key=os.environ["SARVAM_API_KEY"],
)


# ---------- Tool 3: a plain Python function tool (not an MCP server) ----------

# Only these programs can be started. This is a guardrail, not a sandbox:
# "python" can still run any code, so only point the agent at a workspace you trust.
ALLOWED_COMMANDS = {"python", "python3", "pytest", "ruff", "ls", "cat", "grep", "git"}
ALLOWED_GIT_SUBCOMMANDS = {"status", "diff", "log"}  # read-only git
MAX_OUTPUT_CHARS = 4000


def _truncate(text: str) -> str:
    if len(text) <= MAX_OUTPUT_CHARS:
        return text
    return text[:MAX_OUTPUT_CHARS] + f"\n... [truncated {len(text) - MAX_OUTPUT_CHARS} chars]"


def run_shell(command: str) -> dict:
    """Runs one command inside the workspace folder, for example to run tests or a linter.

    Args:
        command: The command line to run, such as "python -m unittest" or "ruff check .".
            Pipes, redirects and && are not supported.

    Returns:
        A dict with exit_code, stdout and stderr (long output is truncated).
    """
    try:
        args = shlex.split(command)
    except ValueError as e:
        return {"exit_code": -1, "stdout": "", "stderr": f"Could not parse command: {e}"}

    if not args:
        return {"exit_code": -1, "stdout": "", "stderr": "Empty command."}
    if args[0] not in ALLOWED_COMMANDS:
        return {
            "exit_code": -1,
            "stdout": "",
            "stderr": f"'{args[0]}' is not allowed. Allowed: {', '.join(sorted(ALLOWED_COMMANDS))}",
        }
    if args[0] == "git" and (len(args) < 2 or args[1] not in ALLOWED_GIT_SUBCOMMANDS):
        return {
            "exit_code": -1,
            "stdout": "",
            "stderr": f"Only these git subcommands are allowed: {', '.join(sorted(ALLOWED_GIT_SUBCOMMANDS))}",
        }

    try:
        result = subprocess.run(
            args,  # a list, and no shell=True, so ; | && $( ) are never interpreted
            cwd=WORKSPACE,
            capture_output=True,
            text=True,
            timeout=60,
        )
    except subprocess.TimeoutExpired:
        return {"exit_code": -1, "stdout": "", "stderr": "Command timed out after 60 seconds."}
    except FileNotFoundError:
        return {"exit_code": -1, "stdout": "", "stderr": f"'{args[0]}' is not installed."}

    return {
        "exit_code": result.returncode,
        "stdout": _truncate(result.stdout),
        "stderr": _truncate(result.stderr),
    }


root_agent = Agent(
    model=sarvam_model,
    name="coding_agent",
    description="A basic coding agent that edits files in a workspace, checks GitHub, and runs tests.",
    instruction=(
        f"You are a careful coding assistant. Your workspace is {WORKSPACE}. "
        "Use the filesystem tools to read and edit files there, always with absolute paths inside the workspace. "
        "Use the GitHub tools to read code, issues and pull requests; they are read-only. "
        "When the user says 'my' repos, call get_me first to get their GitHub login. "
        "Read a file before you change it, and keep edits small. "
        "After every edit, verify it with run_shell: run the tests (for example 'python -m unittest' or 'pytest') "
        "or a linter ('ruff check .'), read the result, and fix what fails before you say you are done. "
        "If there are no tests or linter, say so instead of claiming the change works. "
        "run_shell takes one command, without pipes, redirects or &&."
    ),
    tools=[
        # Tool 1: filesystem MCP, scoped to the workspace (same pattern as exp08)
        McpToolset(
            connection_params=StdioConnectionParams(
                server_params=StdioServerParameters(
                    command="npx",
                    args=["-y", "@modelcontextprotocol/server-filesystem", WORKSPACE],
                ),
                timeout=30,
            ),
        ),
        # Tool 2: hosted GitHub MCP, read-only, trimmed to a few read tools
        McpToolset(
            connection_params=StreamableHTTPConnectionParams(
                url="https://api.githubcopilot.com/mcp/",
                headers={
                    "Authorization": f"Bearer {github_token}",
                    "X-MCP-Readonly": "true",
                    "X-MCP-Toolsets": "context,repos,issues,pull_requests",
                },
                timeout=30,
            ),
            # get_me stays in: the instruction relies on it (the exp08 lesson).
            tool_filter=[
                "get_me",
                "get_file_contents",
                "search_code",
                "list_issues",
                "issue_read",
                "list_pull_requests",
                "pull_request_read",
            ],
        ),
        # Tool 3: plain function tool
        run_shell,
    ],
)
