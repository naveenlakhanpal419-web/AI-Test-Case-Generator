from sqlalchemy import text

from app.database.connection import engine


def save_test_cases(requirement_id, test_cases):

    query = text("""
        INSERT INTO test_cases (
            requirement_id,
            test_case_id,
            scenario,
            test_type,
            preconditions,
            test_steps,
            expected_result,
            priority
        )
        VALUES (
            :requirement_id,
            :test_case_id,
            :scenario,
            :test_type,
            :preconditions,
            :test_steps,
            :expected_result,
            :priority
        )
    """)

    with engine.begin() as connection:

        for test_case in test_cases:

            connection.execute(
                query,
                {
                    "requirement_id": requirement_id,
                    "test_case_id": test_case.test_case_id,
                    "scenario": test_case.scenario,
                    "test_type": test_case.test_type,
                    "preconditions": test_case.preconditions,
                    "test_steps": test_case.test_steps,
                    "expected_result": test_case.expected_result,
                    "priority": test_case.priority
                }
            )
            
def get_test_cases(requirement_id):
    query = text("""
        SELECT *
        FROM test_cases
        WHERE requirement_id = :requirement_id
    """)

    with engine.connect() as connection:
        result = connection.execute(
            query,
            {"requirement_id": requirement_id}
        )

        return result.mappings().all()