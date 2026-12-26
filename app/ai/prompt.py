def build_test_case_prompt(requirement):

    prompt = f"""
    You are an experienced Software QA Engineer.

    Generate test cases based on the following requirement:

    {requirement}

    Return ONLY valid JSON using this exact structure:

    {{
        "test_cases": [
            {{
                "test_case_id": "TC_001",
                "scenario": "Test scenario",
                "test_type": "Positive",
                "preconditions": "Required preconditions",
                "test_steps": "Steps to execute",
                "expected_result": "Expected outcome",
                "priority": "High"
            }}
        ]
    }}

    Rules:
    1. Generate positive and negative test cases.
    2. Generate boundary test cases where applicable.
    3. Use unique test case IDs starting from TC_001.
    4. Priority must be Low, Medium, High, or Critical.
    5. Include all required fields.
    6. Return JSON only. Do not include Markdown or explanations.
    """

    return prompt