import app.service.ai_service as ai_service
from app.schema.test_case_collection import TestCaseCollection as CollectionSchema


def test_generate_and_validate_test_cases(monkeypatch):

    fake_ai_response = """
    {
        "test_cases": [
            {
                "test_case_id": "TC_001",
                "scenario": "Verify successful payment",
                "test_type": "Positive",
                "preconditions": "Valid payment details are available",
                "test_steps": "Send a valid payment request",
                "expected_result": "Payment should be successful",
                "priority": "High"
            }
        ]
    }
    """

    monkeypatch.setattr(
        ai_service,
        "generate_test_cases",
        lambda requirement: fake_ai_response
    )

    result = ai_service.generate_and_validate_test_cases(
        "Create a payment API"
    )

    assert isinstance(result, CollectionSchema)
    assert result.test_cases[0].test_case_id == "TC_001"