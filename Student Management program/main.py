
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

import models
import schemas
from database import engine, get_db

# Create database tables
models.Base.metadata.create_all(bind=engine)

# Create FastAPI application
app = FastAPI(title="Student Management System")


# 1. Add Student
@app.post("/students/")
def add_student(student: schemas.StudentCreate,
                db: Session = Depends(get_db)):

    new_student = models.Student(
        name=student.name,
        age=student.age
    )

    db.add(new_student)
    db.commit()
    db.refresh(new_student)

    return new_student


# 2. Display All Students
@app.get("/students/")
def get_students(db: Session = Depends(get_db)):
    return db.query(models.Student).all()


# 3. Search Student
@app.get("/students/search/{name}")
def search_student(name: str, db: Session = Depends(get_db)):

    student = db.query(models.Student).filter(
        models.Student.name.ilike(name)
    ).first()

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return student


# 4. Delete Student
@app.delete("/students/{student_id}")
def delete_student(student_id: int,
                   db: Session = Depends(get_db)):

    student = db.query(models.Student).filter(
        models.Student.id == student_id
    ).first()

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    db.delete(student)
    db.commit()

    return {"message": "Student deleted successfully"}
