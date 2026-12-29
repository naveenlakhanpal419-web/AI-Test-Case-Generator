import pytest
from deepeval.test_case import LLMTestCase 

from evaluation.metrics.correctness_metrics import correctness_metric

def test_correct_payment_api_test_case():
    test_case=LLMTestCase(
        input="Payment API must reject negative payment amounts.",
        actual_output="""
        Test Scenario: Verify payment API rejects negative amounts.
        Test Steps:
        1. Send a payment request with amount -500.
        2. Check the API response.
        Expected Result: API should reject the request with an appropriat evalidation error.
        """,
        
        expected_output="""
        Test Scenario: verify payment API rejects negative amounts.
        Test Steps.
        1. Send a payment requst with amount -500.
        2. Check the API response.
        Expected Result: API should reject the request with an appropriate validation error.
        """
    )
    
    correctness_metric.measure(test_case)
    
    print("Evaluation Score:",correctness_metric.score)
    print("Evaluation Score:", correctness_metric.reason)
    
    assert correctness_metric.is_successful(),(
        "Positive test scenario failed evaluation"
    )