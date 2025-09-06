from strands import Agent, tool
from strands_tools import retrieve, http_request
from model import model

RESEARCH_ASSISTANT_PROMPT = """
You are a specialized research assistant. Focus only on providing
factual, well-sourced information in response to research questions.
Always cite your sources when possible.
"""


@tool
def research_assistant(query: str) -> str:
    try:
        research_agent = Agent(
            model=model,
            system_prompt=RESEARCH_ASSISTANT_PROMPT,
            tools=[retrieve, http_request]
        )

        response = research_agent(query)
        return str(response)
    except Exception as e:
        return f"Error in research assistant: {str(e)}"
