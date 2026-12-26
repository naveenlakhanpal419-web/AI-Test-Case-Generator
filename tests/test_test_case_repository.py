from app.database.test_case_repository import get_test_cases


def test_get_test_cases():
    test_cases = get_test_cases(4)

    print(test_cases)

    assert len(test_cases) > 0

    for test_case in test_cases:
        assert test_case["requirement_id"] == 4