import os
from dotenv import load_dotenv
from deepeval.models import GeminiModel

load_dotenv()

evaluator = GeminiModel(
    model="gemini-3.5-flash-lite",
    api_key=os.getenv("GEMINI_API_KEY"),
    temperature=0
)

