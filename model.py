import os
import dotenv
from strands.models.openai import OpenAIModel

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
