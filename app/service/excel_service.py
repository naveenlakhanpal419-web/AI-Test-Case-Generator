import pandas as pd
from pathlib import Path

def export_test_cases_to_excel(
    data,
    file_path="exports/test_cases.xlsx"
):
    file_path = Path(file_path)

    file_path.parent.mkdir(parents=True, exist_ok=True)

    test_cases = data["test_cases"]

    df = pd.DataFrame(test_cases)

    df.insert(0, "requirement_name", data.get("requirement_name", ""))
    df.insert(1, "testing_type", data.get("testing_type", ""))

    df.to_excel(file_path, index=False, engine="openpyxl")

    return file_path
