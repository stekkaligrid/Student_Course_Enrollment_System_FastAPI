from sqlalchemy.orm import Session
import models




def create_student(db : Session,student):
    db_student = models.Student(**student.dict(exclude={"password"}))
    db.add(db_student)
    db.commit()
    db.refresh(db_student)
    return db_student

def get_students(db : Session):
    return db.query(models.Student).all()

def create_course(db: Session, course):
    db_course = models.Course(**course.dict(exclude={"password"}))
    db.add(db_course)
    db.commit()
    db.refresh(db_course)
    return db_course

def get_courses(db : Session):
    return db.query(models.Course).all()

def enroll_students(db: Session, enrollment):
    db_enroll = models.Enrollment(**enrollment.dict(exclude={"password"}))
    db.add(db_enroll)
    db.commit()
    db.refresh(db_enroll)
    return db_enroll


