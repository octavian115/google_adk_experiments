# exp09_coding_agent

**Goal:** A basic coding agent that combines three kinds of tools:

1. **Filesystem MCP** (stdio, `npx @modelcontextprotocol/server-filesystem`), scoped to `workspace/` only.
2. **GitHub MCP** (hosted, StreamableHTTP, read-only), with `tool_filter` keeping 7 read tools:
   `get_me`, `get_file_contents`, `search_code`, `list_issues`, `issue_read`, `list_pull_requests`, `pull_request_read`.
3. **`run_shell(command)`**, a plain Python function tool (not MCP): command allowlist, `shlex.split`,
   no `shell=True`, `cwd` fixed to `workspace/`, 60 s timeout, returns `exit_code`/`stdout`/`stderr` truncated.

The instruction tells the agent to verify every edit by running tests or a linter.
`workspace/` has a tiny `calculator.py` with unittest tests to try it on.

Model: Sarvam (`openai/deepseekv4.1-flash-1017`) via `LiteLlm`, same as exp08. Keys come from the root `.env`
(`SARVAM_API_KEY`, `GITHUB_TOKEN`).

**Run** (from the repo root):

```bash
uv run adk web                      # pick exp09_coding_agent
uv run adk run exp09_coding_agent   # or in the terminal
```

Try: "Add a multiply function to calculator.py with a test, then run the tests."
Or: "Make divide raise a clear error on zero and prove it with a test."

**Notes:**
- The allowlist is a guardrail, not a sandbox: `python` can run any code in the workspace.
- `pytest` and `ruff` are allowed but not installed by this repo; `python -m unittest` works with no extra install.
- GitHub tool names change between server versions. If one in `tool_filter` disappears, the agent just won't see it;
  check the names at github.com/github/github-mcp-server.

**Learned:**
