
from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from fastapi.openapi.docs import get_swagger_ui_html
from sqlalchemy.orm import Session

from database import engine, get_db
from models import Base, Student, User
from schemas import StudentCreate, UserCreate, UserResponse, Token

from auth import (
    hash_password,
    verify_password,
    create_access_token,
    get_current_user
)

from services import (
    create_student,
    get_all_students,
    search_student,
    delete_student
)


# Create database tables
Base.metadata.create_all(bind=engine)


# Initialize FastAPI
app = FastAPI(
    title="Student Management API",
    description="Student API with JWT Authentication and Business Logic",
    version="1.0.0",
    docs_url=None
)


# Restore classic Swagger UI
@app.get("/docs", include_in_schema=False)
def custom_swagger_ui():
    return get_swagger_ui_html(
        openapi_url=app.openapi_url,
        title=app.title + " - Swagger UI",
        swagger_js_url=(
            "https://cdn.jsdelivr.net/npm/swagger-ui-dist@5/"
            "swagger-ui-bundle.js"
        ),
        swagger_css_url=(
            "https://cdn.jsdelivr.net/npm/swagger-ui-dist@5/swagger-ui.css"
        )
    )


# Home API
@app.get("/")
def home():
    return {
        "message": "Student Management API is running"
    }


# Register User
@app.post("/register", response_model=UserResponse)
def register_user(
    user: UserCreate,
    db: Session = Depends(get_db)
):

    existing_user = db.query(User).filter(
        User.email == user.email
    ).first()

    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )

    new_user = User(
        email=user.email,
        hashed_password=hash_password(user.password)
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


# Login User
@app.post("/login", response_model=Token)
def login_user(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):

    user = db.query(User).filter(
        User.email == form_data.username
    ).first()

    if not user or not verify_password(
        form_data.password,
        user.hashed_password
    ):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password",
            headers={"WWW-Authenticate": "Bearer"}
        )

    access_token = create_access_token(
        data={"sub": user.email}
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }


# Add Student
@app.post("/students")
def add_student(
    student: StudentCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    return create_student(db, student)


# Get All Students
@app.get("/students")
def read_students(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    return get_all_students(db)


# Get Student By ID
@app.get("/students/{student_id}")
def read_student(
    student_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    return search_student(db, student_id)


# Delete Student
@app.delete("/students/{student_id}")
def remove_student(
    student_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    return delete_student(db, student_id)
