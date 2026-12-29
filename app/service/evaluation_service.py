
import json

from deepeval.test_case import LLMTestCase
from evaluation.metrics.correctness_metrics import correctness_metric


def evaluate_test_case(requirement, test_case):

    actual_output = json.dumps(
        test_case.model_dump(),
        indent=2
    )

    evaluation_case = LLMTestCase(
        input=requirement,
        actual_output=actual_output
    )

    correctness_metric.measure(evaluation_case)

    return {
        "score": correctness_metric.score,
        "reason": correctness_metric.reason,
        "passed": correctness_metric.is_successful()
    }
