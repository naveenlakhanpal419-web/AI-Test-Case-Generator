from google import genai
from app.core.config import GEMINI_API_KEY
from app.ai.prompt import build_test_case_prompt

client=genai.Client(api_key=GEMINI_API_KEY)

def generate_response(prompt):
    
    response=client.models.generate_content(
        model ="gemini-3.5-flash-lite",
        contents=prompt
    )
    
    return response.text


def generate_test_cases(requirement):

    prompt = build_test_case_prompt(requirement)

    response = generate_response(prompt)

    return response