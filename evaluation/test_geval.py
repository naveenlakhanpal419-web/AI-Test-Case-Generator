from deepeval.metrics import GEval
from deepeval.test_case import LLMTestCaseParams
from evaluator_config import evaluator
from test_llm_case import test_case

correctness_metric=GEval(
    name="Test case correctness",
    criteria="""
    Evaluate whether the generated test cases correctly follow the given requirement.
    
    check:
    1.whether test scnarios match the requirement.
    2.Whether thest steps are logically correct.
    3.Whether expected results are accurate.
    4. Whether important requirement details are missing
    """,
    
    evaluation_params=[
        LLMTestCaseParams.INPUT,
        LLMTestCaseParams.ACTUAL_OUTPUT,
        LLMTestCaseParams.EXPECTED_OUTPUT
    ],
    model=evaluator,
    threshold=0.7
)
correctness_metric.measure(test_case)

print("Correctness score:",correctness_metric.score)
print("Evaluation Reason:",correctness_metric.reason)
print("Test Passed:",correctness_metric.is_successful())