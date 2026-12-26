
from pydantic import ValidationError
from app.schema.test_case_collection import TestCaseCollection
from app.ai.gemini_client import generate_test_cases


def validate_ai_response(ai_response):

    try:
        if isinstance(ai_response, str):
            result = TestCaseCollection.model_validate_json(ai_response)

        elif isinstance(ai_response, dict):
            result = TestCaseCollection.model_validate(ai_response)

        else:
            raise TypeError("AI response must be a JSON string or dictionary")

        return result

    except ValidationError as error:
        print("AI response validation failed:")
        print(error)
        return None


def generate_and_validate_test_cases(requirement):

    ai_response = generate_test_cases(requirement)

    validated_data = validate_ai_response(ai_response)

    return validated_data
