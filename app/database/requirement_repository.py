from sqlalchemy import text

from app.database.connection import engine


def save_requirement(requirement_name, requirement_description, testing_type):

    query = text("""
        INSERT INTO requirements (
            requirement_name,
            requirement_description,
            testing_type
        )
        VALUES (
            :requirement_name,
            :requirement_description,
            :testing_type
        )
    """)

    with engine.begin() as connection:

        result = connection.execute(
            query,
            {
                "requirement_name": requirement_name,
                "requirement_description": requirement_description,
                "testing_type": testing_type
            }
        )

        return result.lastrowid
    
def get_requirements():

    query = text("""
        SELECT *
        FROM requirements
        ORDER BY created_at DESC
    """)

    with engine.connect() as connection:

        result = connection.execute(query)

        return result.mappings().all()    