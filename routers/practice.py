from fastapi import APIRouter,Depends
from dependencies.common import verify_token
from dependencies.common import get_employee,get_db

router=APIRouter(prefix="/practice",
                 tags=["MYPractice"]
                )


from sqlalchemy.orm import Session
from fastapi import Depends
from sqlalchemy import text

@router.get("/employee")
def employee(
    user:dict=Depends(verify_token),
    emp:dict=Depends(get_employee),
    db:str=Depends(get_db)
):
    return {
        "message":"Employee details retreive successfully",
        "user":user,
        "employee":emp,
        "session":db
    }
    
    
@router.get("/database",status_code=200)
def database_session(db:Session=Depends(get_db)):
    result = db.execute(text("SELECT 2"))
    value = result.scalar()

    return {
        "message": "Database connected successfully",
        "result": value
    }
    
    
    
#from dependencies.common import verify_access
#employee_details
#get_person,get_company


# router=APIRouter(prefix="/practice",
#                  tags=["MYPractice"]
#                 )
# @router.get("/welcome")
# def welcome(msg:str=Depends(get_user)):
#     return {
#         "msg":msg
#     }

# @router.get("/about")
# def about(msg:str=Depends(get_message)):
#     return {
#         "about":msg
#     }
  
  
# @router.get("/profile")
# def profile(user:dict=Depends(get_person),
#             company:str=Depends(get_company)):
#     return {
#         "user":user,
#         "company":company
#     }
# @router.get("/employee-details")
# def employees(msg:dict=Depends(employee_details)):
#     return msg



# router=APIRouter(prefix="/practice",
#                 tags=["MYPractice"],
#                 dependencies=[Depends(verify_access)])
                
# @router.get("/dashboard")
# def dashboard():
#     return {"message":'welcome to dashboard'}

# @router.get("/reports")
# def reports():
#     return {"message":'welcome to reports'}


#autheticate dependices

# @router.get("/account")
# def account(user: dict = Depends(verify_token)):
#     return {
#         "message": "Login successful",
#         "user":user
#         } 

#database dependencies

# @router.get("/session")
# def session(db:str=Depends(get_session)):
#     return{
#         "message":db
#     }
