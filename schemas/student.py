from pydantic import BaseModel,Field,ConfigDict
from services.demo_service import calculate_grade


class StudentCreate(BaseModel):
    student_id:int=Field(gt=0)
    name:str=Field(min_length=3,max_length=30)
    marks:float=Field(ge=0,le=100)

class StudentUpdate(BaseModel):
    name:str=Field(min_length=3,max_length=30)
    marks:float=Field(ge=0,le=100)

class StudentPatch(BaseModel):
    name:str|None=Field(default=None,min_length=3,max_length=30)
    marks:float|None=Field(default=None,ge=0,le=100)
    

class StudentResponse(BaseModel): 
    student_id:int=Field(gt=0)
    name:str=Field(min_length=3,max_length=30)
    marks:float=Field(ge=0,le=100)
    grade:str=Field()
    model_config=ConfigDict(from_attributes=True)
