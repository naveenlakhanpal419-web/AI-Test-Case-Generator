from app.database.requirement_repository import save_requirement
from app.database.requirement_repository import get_requirements


def test_save_requirement():

    requirement_id = save_requirement(
        requirement_name="Login API",
        requirement_description="Verify login with valid and invalid credentials",
        testing_type="API Testing"
    )

    assert requirement_id is not None
    assert requirement_id > 0
 
def test_get_requirements():

    requirements = get_requirements()

    assert len(requirements) > 0

    print(requirements)    