
import json
from pathlib import Path


# Locate benchmark_dataset.json relative to this Python file
BENCHMARK_FILE = (
    Path(__file__).parent
    / "benchmark_dataset.json"
)


def load_benchmark_dataset():
    """
    Load benchmark records from the JSON dataset.

    Returns:
        list: A list of benchmark records.
    """

    if not BENCHMARK_FILE.exists():
        raise FileNotFoundError(
            f"Benchmark dataset not found: {BENCHMARK_FILE}"
        )

    with open(BENCHMARK_FILE, "r", encoding="utf-8") as file:
        benchmark_data = json.load(file)

    if not isinstance(benchmark_data, list):
        raise ValueError(
            "Benchmark dataset must contain a JSON list."
        )

    return benchmark_data
