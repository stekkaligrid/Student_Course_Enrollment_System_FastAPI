from fastapi import FastAPI
from database import engine
import models
from routers import student,course

app = FastAPI()

models.Base.metadata.create_all(bind=engine)

app.include_router(student.router, prefix="/students", tags=["Students"])
app.include_router(course.router, prefix="/courses", tags=["Courses"])