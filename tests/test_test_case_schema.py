from app.schema.test_case_collection import TestCaseCollection

collection = TestCaseCollection(
    test_cases=[
        {
            "test_case_id": "TC_001",
            "scenario": "Verify successful payment",
            "test_type": "Positive",
            "preconditions": "Valid payment details",
            "test_steps": "Send POST request",
            "expected_result": "Payment created",
            "priority": "High"
        },
        {
            "test_case_id": "TC_002",
            "scenario": "Verify missing payment amount",
            "test_type": "Negative",
            "preconditions": "Payment API is available",
            "test_steps": "Send request without amount",
            "expected_result": "Request rejected",
            "priority": "Medium"
        }
    ]
)

data = collection.model_dump()


print(data)
#print(data["test_cases"][1]["priority"])
for test_case in data["test_cases"]:
    print(test_case["test_case_id"], "-", test_case["scenario"])

json_data=collection.model_dump_json(indent=4)    

with open("exports/test_cases.json", "w", encoding="utf-8") as file:
    file.write(json_data)