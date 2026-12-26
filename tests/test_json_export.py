from app.service.json_service import export_test_cases


def test_export_test_cases():

    data = {
        "test_cases": [
            {
                "test_case_id": "TC_001",
                "scenario": "Verify successful payment",
                "priority": "High"
            }
        ]
    }

    file_path = export_test_cases(data, "exports/test_output.json")

    assert file_path.exists()