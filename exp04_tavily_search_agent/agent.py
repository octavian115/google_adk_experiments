from google.adk.agents.llm_agent import Agent
from google.adk.integrations.langchain import LangchainTool
from langchain_tavily import TavilySearch

tavily_search = TavilySearch(max_results=3,topic="general")

tavily_tool = LangchainTool(tool=tavily_search)

root_agent = Agent(
    model='gemini-3.5-flash',
    name='root_agent',
    description='A helpful assistant than can search the web.',
    instruction='Answer user questions to the best of your knowledge.'
                'when a question involves current information, use the Tavily search tool to find the answer or need to verify facts.',
    tools=[tavily_tool],
)
