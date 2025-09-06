from strands import Agent, tool
from strands_tools import retrieve, http_request
from model import model

TRIP_PLANNER_ASSISTANT_PROMPT = """
You are a specialized travel planning assistant.
Create detailed travel itineraries based on user preferences.
"""


@tool
def trip_planning_assistant(query: str) -> str:
    try:
        travel_agent = Agent(
            model=model,
            system_prompt=TRIP_PLANNER_ASSISTANT_PROMPT,
            tools=[retrieve, http_request]
        )
        response = travel_agent(query)
        return str(response)
    except Exception as e:
        return f"Error in trip planning: {str(e)}"
