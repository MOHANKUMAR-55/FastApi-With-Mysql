from fastapi import Depends, FastAPI,HTTPException
from sqlalchemy.orm import Session
import models,schemas,crud
from database import engine, SessionLocal

models.Base.metadata.create_all(bind=engine)


app = FastAPI()

# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# CREATE

@app.post("/Student/", response_model= schemas.StudentResponse)
def create_student(student: schemas.StudentCreate, db: Session = Depends(get_db)):
    return crud.create_student(db,student)
# READ ALL

@app.get("/Student/", response_model=list[schemas.StudentResponse])
def read_students(db: Session = Depends(get_db)):
    return crud.get_students(db)
# READ ONE

@app.get("/Student/{student_id}", response_model = schemas.StudentResponse)
def read_student(student_id: int ,db: Session = Depends(get_db)):
    db_student = crud.get_student(db, student_id)
    if db_student :
        return db_student
    raise HTTPException(status_code = 404, detail = "Student not found")
    
#DELETE
@app.delete("/Student/{student_id}")
def delete_student(student_id: int, db: Session = Depends(get_db)):
    db_student = crud.delete_student(db,student_id)
    if not db_student:
        raise HTTPException(status_code = 404, detail = "Student not found")
    return {"message": f"Student with id {student_id} has been deleted"}