from google.adk.agents.llm_agent import Agent
from google.adk.tools import google_search
from google.adk.models.lite_llm import LiteLlm

from google.genai import types

root_agent = Agent(
    model=LiteLlm(model='openai/gpt-4o-mini'),
    name='root_agent',
    description='A helpful assistant for user questions.',
    instruction=('Answer user questions to the best of your knowledge. '
                 'Use google search when you need current information or need to verify facts.'),
    tools=[google_search],
)

