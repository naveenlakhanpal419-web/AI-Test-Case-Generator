from app.service.json_service import import_test_cases
from app.schema.test_case_collection import TestCaseCollection as CollectionSchema
from pydantic import ValidationError
import pytest

def test_import_test_cases():

    data = import_test_cases("exports/test_cases.json")

    assert isinstance(data, CollectionSchema)
    assert data.test_cases[0].test_case_id == "TC_001"
    
    
def test_import_invalid_test_cases():

    with pytest.raises(ValidationError) as error:
        import_test_cases("exports/test_invalid.json")
    print(error.value)