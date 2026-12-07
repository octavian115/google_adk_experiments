from google.adk.agents.llm_agent import Agent
from google.adk.code_executors import BuiltInCodeExcecutor

root_agent = Agent(
    model='gemini-3.5-flash',
    name='root_agent',
    description='A helpful assistant that can write and run python code.',
    instruction='Answer user questions to the best of your knowledge.'
                'when a question involves calculations, data analysis, or anything '
                'that benefits from code execution, write and run python code to answer the question. then exlain the result.',
    code_executor=BuiltInCodeExcecutor(),
)
