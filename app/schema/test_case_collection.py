from pydantic import BaseModel
from app.schema.test_case import TestCaseSchema

class TestCaseCollection(BaseModel):
    test_cases: list[TestCaseSchema]