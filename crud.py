from sqlalchemy.orm import Session
import models,schemas


def create_user(db: Session, user: schemas.CreateUser):
    db_student = models.Student(**user.dict())
    db.add(db_student)
    db.commit()
    db.refresh(db_student)
    return db_student

def get_Students(db: Session):
    return db.query(models.Student).all()

def get_Student(db: Session, student_id: int):
    return db.query(models.Student).filter(models.Student.id == student_id).first()

def delete_student(db: Session, student_id: int):
    db_student = db.query(models.Student).filter(models.Student.id == student_id).first()
    if db_student:
        db.delete(db_student)
        db.commit()
    return student_id
