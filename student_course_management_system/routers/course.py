from fastapi import APIRouter,Depends
import schemas,crud
from database import SessionLocal
from sqlalchemy.orm import Session

router = APIRouter()

def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=schemas.CourseResponse)
async def create_course(course : schemas.CourseCreate, db : Session = Depends(get_db)):
    return crud.create_course(db, course)

@router.get("/", response_model=list[schemas.CourseResponse])
async def get_courses(db : Session = Depends(get_db)):
    return crud.get_courses(db)

@router.post("/enroll")
async def enroll_students(data : schemas.EnrollCreate, db : Session = Depends(get_db)):
    return crud.enroll_students(db, data)


