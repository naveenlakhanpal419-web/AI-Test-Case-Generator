from pydantic import BaseModel, Field,field_validator
from typing import Literal

class TestCaseSchema(BaseModel):
    test_case_id:str
    scenario:str=Field(min_length=5)
    test_type:str
    preconditions:str
    test_steps:str
    expected_result:str
    priority:Literal["Low","Medium","High","Critical"]
    
    @field_validator("test_case_id")
    @classmethod
    def validate_test_case_id(cls, value):
        if not (
            value.startswith("TC_")
            and len(value)==6
            and value[3:].isdigit()
        ):
            raise ValueError("Test case ID must follow format TC_001")
    
        return value    
    
