from fastapi import FastAPI
from routers.students import router as student_router
from routers.practice import router as practice_router
#from routers.practice import router as name_router
from core.config import settings
from db import Base, engine
from models.student import Student
app=FastAPI(title=settings.APP_NAME,
            version=settings.APP_VERSION,
            debug=settings.DEBUG,
            description=settings.DESCRIPTION
    
)
Base.metadata.create_all(bind=engine)
app.include_router(practice_router)
app.include_router(student_router)
#app.include_router(name_router)
