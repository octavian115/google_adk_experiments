from datetime import datetime
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from google.adk.agents.llm_agent import Agent
from google.adk.code_executors import BuiltInCodeExecutor
from google.adk.integrations.langchain import LangchainTool
from google.adk.tools.agent_tool import AgentTool
from langchain_tavily import TavilySearch

MODEL = 'gemini-3.5-flash'


# --- Tool 1: plain Python function (from exp05) ---
def get_current_time(time_zone: str) -> dict:
    """Get the current date and time in a specified IANA time zone.

    Use this whenever the user asks what time or date it is somewhere.

    Args:
        time_zone: IANA time zone name, e.g. "America/New_York", "Europe/London".

    Returns:
        A dict with status ("success" or "error") and either date/time/weekday or an error_message.
    """
    try:
        tz = ZoneInfo(time_zone)
    except (ZoneInfoNotFoundError, ValueError):
        return {"status": "error",
                "error_message": f"Unknown time zone: {time_zone}. Please provide a valid IANA time zone."}
    now = datetime.now(tz)
    return {"status": "success",
            "time_zone": time_zone,
            "date": now.strftime("%Y-%m-%d"),
            "time": now.strftime("%H:%M:%S"),
            "weekday": now.strftime("%A")}


# --- Tool 2: LangChain Tavily search (from exp04) ---
tavily_tool = LangchainTool(tool=TavilySearch(max_results=3, topic="general"))


# --- Tool 3: Gemini code execution (from exp03), wrapped as an agent ---
# Gemini's built-in code execution can't be combined with function tools in
# the same agent, so it lives in its own sub-agent that the root agent calls
# like any other tool via AgentTool.
code_agent = Agent(
    model=MODEL,
    name='code_executor_agent',
    description='Writes and runs Python code for calculations, data analysis and anything needing exact computation.',
    instruction=('You solve the task you are given by writing and running Python code. '
                 'Return the final result and a one-line explanation of how you got it.'),
    code_executor=BuiltInCodeExecutor(),
)


root_agent = Agent(
    model=MODEL,
    name='root_agent',
    description='An assistant that can tell the time anywhere, search the web, and run Python code.',
    instruction=(
        'You are a helpful assistant with three tools. Pick the right one for each part of the question:\n'
        '- get_current_time: for the current date or time anywhere. Convert place names to IANA time zones '
        'yourself (Mumbai -> Asia/Kolkata, New York -> America/New_York, London -> Europe/London).\n'
        '- tavily_search: for current events, recent facts, or anything you need to verify. Cite the URLs you use.\n'
        '- code_executor_agent: for calculations, unit conversions, date arithmetic or data analysis. '
        'Pass it a clear, self-contained task.\n'
        'You can combine tools, e.g. get the time first and then calculate with it. '
        'If a tool returns an error, explain it and ask the user to clarify. '
        'Answer directly when no tool is needed.'
    ),
    tools=[get_current_time, tavily_tool, AgentTool(agent=code_agent)],
)
