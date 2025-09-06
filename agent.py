import os
import dotenv
import asyncio
from strands import Agent
from strands.models.openai import OpenAIModel
from strands_tools import calculator

dotenv.load_dotenv()

model = OpenAIModel(
    client_args={
        "api_key": os.getenv("OPENAI_API_KEY")
    },
    model_id="gpt-4o-mini",
    params={
        "max_tokens": 300,
        "temperature": 0.1
    }
)

agent = Agent(
    model=model,
    tools=[calculator],
    callback_handler=None
)

async def process_streaming_response():
    prompt = "What is 25 * 48 and explain the calculation"
    agent_stream = agent.stream_async(prompt)

    async for event in agent_stream:
        if "data" in event:
            print(event["data"], end="", flush=True)
        elif "current_tool_use" in event and event["current_tool_use"].get("name"):
            print(f"\n[Tool use delta for: {event['current_tool_use']['name']}]")

if __name__ == "__main__":
    asyncio.run(process_streaming_response())
