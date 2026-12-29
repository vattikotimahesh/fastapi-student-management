
from db import SessionLocal 

from fastapi import Query
from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

security = HTTPBearer()

def verify_token(
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    token = credentials.credentials

    if token != "fastapi123":
        raise HTTPException(
            status_code=401,
            detail="Invalid token",
            headers={"WWW-Authenticate": "Bearer"}
        )

    return {"username": "admin"}
    
    
def get_db():
    db=SessionLocal()
    print("session started...")
    try:
        yield db
    finally:
        db.close()
        print("session closed")





def get_employee(employee_id:int=Query(gt=0),
                name:str=Query(min_length=3,max_length=30)):
    return{
        "employee_id":employee_id,
        "name":name
    }
    
    
#HTTPException
# def get_user(name:str):
#     return f"Welcome to python development {name}"

# def get_employee(name:str=Query(min_length
# =3,max_length=10)
#                 ,age:int=Query(ge=18,le=60)):
#     return {
#         "name":name,
#         "age":age
#     }

# def get_person(name:str,age:int):
#     return {
#         "name":name,
#         "age":age
#     }
    
# def get_company():
#     return "tech solutions"

#subdependiecs
# def employee_id(emp:int):
#     return emp

# def employee_details(emp_det:int=Depends(employee_id)):
#     return {"employee_id":emp_det,
#             "company":"tech solutions"
#             }

#router_dependecies

# def verify_access(access_code:str):
#     if access_code!="python123":
#         raise HTTPException(status_code=403,detail="Access denied")
    
    
#authgeticate dependecies
