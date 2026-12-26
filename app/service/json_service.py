import json
from pathlib import Path
from app.schema.test_case_collection import TestCaseCollection
import pandas as pd



def export_test_cases(data,file_path="exports/test_cases.json"): #adding python dic into json format in test_cases.json
    file_path=Path(file_path)
    
    file_path.parent.mkdir(parents=True,exist_ok=True)
    
    with open(file_path,"w",encoding="utf-8") as file:
        json.dump(data, file , indent=4)
    return file_path    

# this fucntion is to convert json into dic 
def import_test_cases(file_path="exports/test_cases.json"):
    file_path = Path(file_path)

    with open(file_path, "r", encoding="utf-8") as file:
        data = json.load(file)#--> here

    return TestCaseCollection.model_validate(data)



