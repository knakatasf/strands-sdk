from strands import Agent
from tools import product_recommendation_assistant, research_assistant, trip_planning_assistant
from strands.handlers.callback_handler import PrintingCallbackHandler
from model import model

MAIN_SYSTEM_PROMPT = """
You are an assistant that routes queries to specialized agents:
- For research questions and factual information -> Use the research_assistant tool
- For product recommendations and shopping advice -> Use the product_recommendation_assistant tool
- For travel planning and itineraries -> Use the trip_planning_assistant tool
- For simple questions not requiring specialized knowledge -> Answer directly

If the user's input contains multiple requests, call multiple appropriate tools to answer all the requests from the user.
"""

orchestrator = Agent(
    model=model,
    system_prompt=MAIN_SYSTEM_PROMPT,
    callback_handler=PrintingCallbackHandler(),
    tools=[research_assistant, product_recommendation_assistant, trip_planning_assistant]
)

if __name__ == "__main__":
    query = "I'm looking for hiking boots for a trip to Patagonia and plan a trip from San Francisco to Buenos Aires."

    response = orchestrator(query)
    print(response)

