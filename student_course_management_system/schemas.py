
from pydantic import BaseModel

class StudentCreate(BaseModel):
    name : str
    age : int

class CourseCreate(BaseModel):
    title : str


class EnrollCreate(BaseModel):
    student_id : int
    course_id : int

class StudentResponse(BaseModel):

    id : int
    name : str
    age : int

    class Config:
        from_attributes = True

class CourseResponse(BaseModel):

    id : int
    title : str

    class Config:
        from_attributes = True