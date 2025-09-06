from strands import Agent, tool
from strands_tools import retrieve, http_request
from model import model

PRODUCT_RECOMMENDATION_ASSISTANT_PROMPT = """
You are a specialized product recommendation assistant.
Provide personalized product suggestions based on user preferences.
"""


@tool
def product_recommendation_assistant(query: str) -> str:
    try:
        product_agent = Agent(
            model=model,
            system_prompt=PRODUCT_RECOMMENDATION_ASSISTANT_PROMPT,
            tools=[retrieve, http_request]
        )
        response = product_agent(query)
        return str(response)
    except Exception as e:
        return f"Error in product recommendation: {str(e)}"
