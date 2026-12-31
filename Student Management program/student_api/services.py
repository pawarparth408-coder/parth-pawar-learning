
from sqlalchemy.orm import Session
from fastapi import HTTPException
from models import Student


# Add Student
def create_student(db: Session, student_data):

    existing_student = db.query(Student).filter(
        Student.email == student_data.email
    ).first()

    if existing_student:
        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )

    if student_data.age < 1 or student_data.age > 100:
        raise HTTPException(
            status_code=400,
            detail="Invalid student age"
        )

    new_student = Student(
        name=student_data.name,
        age=student_data.age,
        email=student_data.email
    )

    db.add(new_student)
    db.commit()
    db.refresh(new_student)

    return new_student


# Get All Students
def get_all_students(db: Session):

    return db.query(Student).all()


# Search Student
def search_student(db: Session, student_id: int):

    student = db.query(Student).filter(
        Student.id == student_id
    ).first()

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return student


# Delete Student
def delete_student(db: Session, student_id: int):

    student = search_student(db, student_id)

    db.delete(student)
    db.commit()

    return {"message": "Student deleted successfully"}

