from fastapi import APIRouter,Depends
import schemas
from sqlalchemy.orm import Session
from database import SessionLocal
import crud


router = APIRouter()

def get_db():
    db = SessionLocal()

    try: 
        yield db
    finally:
        db.close()


@router.post("/", response_model=schemas.StudentResponse)
async def create_student(student : schemas.StudentCreate, db : Session = Depends(get_db)):
    return crud.create_student(db,student)

@router.get("/", response_model=list[schemas.StudentResponse])
async def get_students(db : Session = Depends(get_db)):
    return crud.get_students(db)