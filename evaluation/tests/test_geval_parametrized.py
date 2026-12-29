
import pytest
import json

from deepeval.test_case import LLMTestCase
from evaluation.metrics.correctness_metrics import correctness_metric
from evaluation.dataset.benchmark_service import load_benchmark_dataset


benchmark_data = load_benchmark_dataset()


@pytest.mark.parametrize(
    "benchmark",
    benchmark_data,
    ids=[item["benchmark_id"] for item in benchmark_data]
)
def test_benchmark_evaluation(benchmark):

    requirement = benchmark["requirement"]["description"]

    actual_output = json.dumps(
        benchmark["test_case"],
        indent=2
    )

    test_case = LLMTestCase(
        input=requirement,
        actual_output=actual_output
    )

    correctness_metric.measure(test_case)

    print("\nBenchmark ID:", benchmark["benchmark_id"])
    print("Human Judgment:", benchmark["evaluation"]["expected_judgment"])
    print("Human Score:", benchmark["evaluation"]["human_quality_score"])
    print("GEval Score:", correctness_metric.score)
    print("GEval Reason:", correctness_metric.reason)
