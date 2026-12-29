from deepeval.test_case import LLMTestCase

from evaluation.metrics.correctness_metrics import correctness_metric

def test_incorrect_payment_api_test_case():
    
    test_case=LLMTestCase(
        input="Payment API must reject negative payment amounts.",
        actual_output="""
        Test Scenario: Verify payment API accepts negative amounts.
        Test Steps:
        1. Send a payment request with amount -500.
        2. Check the API response.
        Expected Result: API should accept the negative amount.
        """,
        expected_output="""
        Test Scenario: Verify payment API rejects negative amounts.
        Test Steps:
        1. Send a payment request with amount -500.
        2. Check the API response.
        Expected Result: API should reject the request.
        """
    )
    
    correctness_metric.measure(test_case)
    
    print("Negative Scenario Score:", correctness_metric.score)
    print("Evaluation Reason:", correctness_metric.reason)
    
    assert not correctness_metric.is_successful(),(
        "Incorrect test case unexpectedly passed evaluation"
    )