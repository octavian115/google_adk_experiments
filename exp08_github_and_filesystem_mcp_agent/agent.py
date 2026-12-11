import os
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

# Absolute path to the only folder the server may touch(this restricts access)
folder = (Path(__file__).parent / "sandbox_files").resolve()
folder.mkdir(exist_ok=True)  # create if it doesn't exist
ALLOWED_DIR = str(folder)  # convert to string for MCP server params

# Sarvam Token Factory is OpenAI-compatible, so LiteLLM's "openai/" provider
# works when pointed at Sarvam's base URL. The key is account-wide and is read
# from the root .env (SARVAM_API_KEY); the model is picked per request here.
sarvam_model = LiteLlm(
    model="openai/deepseekv4.1-flash-1017",  # DeepSeek V4.1 Flash on Sarvam(openai prefix needed for LiteLlm to recognize it as OpenAI-compatible)
    api_base="https://api.sarvam.ai/v2",
    api_key=os.environ["SARVAM_API_KEY"],
)


root_agent = Agent(
    model=sarvam_model,  # was: model="gemini-3.5-flash"
    name="github_filesystem_agent",
    description=(
        "Helps the user explore files in a sandbox folder and manage GitHub workflows. "
    ),
    instruction=(
        f"You have access to filesystem and GitHub MCP servers. Use their tools to manage local files and handle GitHub workflows."
        f"You help the user explore files in {ALLOWED_DIR}. "
        f"Use the filesystem tools to list folders and read files. "
        f"Always use absolute paths inside that folder."
        f"When the user says 'my' repos or issues, call get_me first to get their GitHub login, and use it in searches."
    ),
    tools=[
        McpToolset(
            connection_params=StdioConnectionParams(
                server_params=StdioServerParameters(
                    command="npx",
                    args=[
                        "-y", "@modelcontextprotocol/server-filesystem", ALLOWED_DIR
                    ],
                ),
                timeout=30,
            ),
            # Read-only to start. Add "write_file", "edit_file" etc. later.
            # tool_filter=["list_directory", "read_text_file", "search_files", "directory_tree"],
        ),
        # GitHub MCP server
        McpToolset(
            connection_params=StreamableHTTPConnectionParams(
                url="https://api.githubcopilot.com/mcp/",
                headers={
                    "Authorization": f"Bearer {github_token}",
                    "X-MCP-Readonly": "true",
                    "X-MCP-Toolsets": "context,repos,issues"},
                timeout=30,
            ),
        ),

    ],
)

# each mcptoolset acts as one client to the MCP server, so you can have multiple agents with different permissions and different allowed directories.