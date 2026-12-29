from deepeval.test_case import LLMTestCase

test_case=LLMTestCase(
    input="Generate payment API test cases",
    actual_output="Verify payment with valid amount and INR",
    expected_output="Verify payment with valid amount and INR"
)

print("Input",test_case.input)
print("Actual_output",test_case.actual_output)
print("Expected output",test_case.expected_output)