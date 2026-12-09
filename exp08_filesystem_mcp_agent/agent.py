from pathlib import Path

from google.adk.agents.llm_agent import Agent
from google.adk.tools.mcp_tool import McpToolset, StdioConnectionParams
from mcp import StdioServerParameters

# Absolute path to the only folder the server may touch(this restricts access)
folder = (Path(__file__).parent / "sandbox_files").resolve()
folder.mkdir(exist_ok=True)  # create if it doesn't exist
ALLOWED_DIR = str(folder)  # convert to string for MCP server params


root_agent = Agent(
    model="gemini-3.5-flash",
    name="filesystem_agent",
    description="Reads and lists files in a sandbox folder.",
    instruction=(
        f"You help the user explore files in {ALLOWED_DIR}. "
        "Use the filesystem tools to list folders and read files. "
        "Always use absolute paths inside that folder."
    ),
    tools=[
        McpToolset(
            connection_params=StdioConnectionParams(
                server_params=StdioServerParameters(
                    command="npx",
                    args=["-y", "@modelcontextprotocol/server-filesystem", ALLOWED_DIR],
                ),
                timeout=30,
            ),
            # Read-only to start. Add "write_file", "edit_file" etc. later.
            # tool_filter=["list_directory", "read_text_file", "search_files", "directory_tree"],
        )
    ],
)

# each mcptoolset acts as one client to the MCP server, so you can have multiple agents with different permissions and different allowed directories.