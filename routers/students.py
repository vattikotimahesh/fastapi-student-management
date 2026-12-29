
from fastapi import Depends, HTTPException, APIRouter, Path, Query
from sqlalchemy.orm import Session
from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError, IntegrityError, OperationalError

from models.student import Student
from dependencies.common import get_db
from services.demo_service import calculate_grade
from schemas.student import (
    StudentCreate,
    StudentPatch,
    StudentResponse,
    StudentUpdate
)

router = APIRouter(
    prefix="/students",
    tags=["Student"]
)


@router.get("/grade")
def get_grade(marks: float = Query(ge=0, le=100)):
    grade = calculate_grade(marks)
    return {
        "marks": marks,
        "grade": grade
    }


@router.get("", response_model=list[StudentResponse])
def get_all_students(db: Session = Depends(get_db)):
    statement = select(Student)
    result = db.scalars(statement).all()
    return result


@router.get("/{student_id}", response_model=StudentResponse)
def get_student(
    student_id: int = Path(gt=0),
    db: Session = Depends(get_db)
):
    student = db.get(Student, student_id)

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="student not found"
        )

    return student


@router.post("", response_model=StudentResponse, status_code=201)
def create_student(
    stu: StudentCreate,
    db: Session = Depends(get_db)
):
    existing_student = db.get(Student, stu.student_id)

    if existing_student is not None:
        raise HTTPException(
            status_code=409,
            detail="student already exists"
        )

    grade = calculate_grade(stu.marks)

    new_student = Student(
        student_id=stu.student_id,
        name=stu.name,
        marks=stu.marks,
        grade=grade
    )

    try:
        db.add(new_student)
        db.commit()

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Database integrity violation"
        )

    except OperationalError:
        db.rollback()
        raise HTTPException(
            status_code=503,
            detail="Database temporarily unavailable"
        )

    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Database operation failed"
        )

    db.refresh(new_student)
    return new_student


@router.put("/{student_id}", response_model=StudentResponse, status_code=200)
def update_student(
    stu: StudentUpdate,
    student_id: int = Path(gt=0),
    db: Session = Depends(get_db)
):
    student = db.get(Student, student_id)

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="student not found"
        )

    grade = calculate_grade(stu.marks)

    student.name = stu.name
    student.marks = stu.marks
    student.grade = grade

    db.commit()
    db.refresh(student)

    return student


@router.patch("/{student_id}", response_model=StudentResponse, status_code=200)
def patch_student(
    stu: StudentPatch,
    student_id: int = Path(gt=0),
    db: Session = Depends(get_db)
):
    student = db.get(Student, student_id)

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="student not found"
        )

    update_data = stu.model_dump(exclude_none=True)

    for key, value in update_data.items():
        setattr(student, key, value)

    if "marks" in update_data:
        student.grade = calculate_grade(student.marks)

    db.commit()
    db.refresh(student)

    return student


@router.delete("/{student_id}", status_code=200)
def delete_student(
    student_id: int = Path(gt=0),
    db: Session = Depends(get_db)
):
    student = db.get(Student, student_id)

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="student not found"
        )

    db.delete(student)
    db.commit()

    return {
        "message": "student deleted successfully",
        "student_id": student_id
    }
